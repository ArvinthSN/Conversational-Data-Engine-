import google.generativeai as genai
from typing import Optional, Dict, Any
import re

from app.core.config import settings


class NLPService:
    """Service for converting natural language to SQL using Gemini API"""
    
    def __init__(self):
        self.provider = "gemini"
        self.fallback_enabled = settings.ENABLE_FALLBACK_NLP
        
        # Configure Gemini API
        if settings.GEMINI_API_KEY:
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.model = genai.GenerativeModel('gemini-pro')
        else:
            self.model = None
    
    def text_to_sql(self, user_query: str, schema_context: Optional[str] = None) -> Dict[str, Any]:
        """Convert natural language to SQL"""
        
        # Try Gemini API first
        if self.model:
            try:
                result = self._gemini_text_to_sql(user_query, schema_context)
                if result["success"]:
                    return result
            except Exception as e:
                print(f"Gemini API error: {str(e)}")
        
        # Fallback to pattern-based converter
        if self.fallback_enabled:
            return self._fallback_text_to_sql(user_query, schema_context)
        
        return {
            "success": False,
            "generated_sql": "",
            "confidence": 0.0,
            "provider": "none",
            "error": "No API key configured and fallback disabled"
        }
    
    def _gemini_text_to_sql(self, user_query: str, schema_context: Optional[str] = None) -> Dict[str, Any]:
        """Use Gemini API to convert text to SQL"""
        
        # Build prompt with schema context
        prompt = self._build_prompt(user_query, schema_context)
        
        try:
            response = self.model.generate_content(prompt)
            generated_sql = self._extract_sql(response.text)
            
            return {
                "success": True,
                "generated_sql": generated_sql,
                "confidence": 0.9,
                "provider": "gemini",
                "explanation": response.text
            }
        except Exception as e:
            return {
                "success": False,
                "generated_sql": "",
                "confidence": 0.0,
                "provider": "gemini",
                "error": str(e)
            }
    
    def _fallback_text_to_sql(self, user_query: str, schema_context: Optional[str] = None) -> Dict[str, Any]:
        """Fallback pattern-based SQL generation"""
        
        query_lower = user_query.lower()
        
        # Pattern matching for common queries
        patterns = {
            r"show (?:all |the )?(\w+)": "SELECT * FROM {table} LIMIT 100;",
            r"(?:list|get) (?:all |the )?(\w+)": "SELECT * FROM {table} LIMIT 100;",
            r"count (?:all |the )?(\w+)": "SELECT COUNT(*) FROM {table};",
            r"find (\w+) where (\w+) (?:is |equals? |= )?['\"]?(\w+)['\"]?": 
                "SELECT * FROM {table} WHERE {column} = '{value}';",
            r"show (\w+) from (\w+)": "SELECT {column} FROM {table} LIMIT 100;",
            r"select (.+) from (\w+)": "SELECT {columns} FROM {table};",
        }
        
        for pattern, template in patterns.items():
            match = re.search(pattern, query_lower)
            if match:
                groups = match.groups()
                
                # Handle different patterns
                if "where" in pattern:
                    sql = template.format(table=groups[0], column=groups[1], value=groups[2])
                elif len(groups) == 2:
                    sql = template.format(column=groups[0], table=groups[1])
                elif len(groups) == 1:
                    sql = template.format(table=groups[0])
                else:
                    sql = template.format(columns=groups[0], table=groups[1])
                
                return {
                    "success": True,
                    "generated_sql": sql,
                    "confidence": 0.6,
                    "provider": "fallback",
                    "explanation": f"Pattern-based conversion: {pattern}"
                }
        
        # Default fallback
        return {
            "success": True,
            "generated_sql": "SELECT * FROM query_logs LIMIT 10;",
            "confidence": 0.3,
            "provider": "fallback",
            "explanation": "No pattern matched. Showing sample query."
        }
    
    def _build_prompt(self, user_query: str, schema_context: Optional[str] = None) -> str:
        """Build prompt for Gemini API"""
        
        base_prompt = f"""You are a SQL expert. Convert the following natural language query into a valid PostgreSQL SQL query.

User Query: {user_query}
"""
        
        if schema_context:
            base_prompt += f"\nDatabase Schema:\n{schema_context}\n"
        
        base_prompt += """
Requirements:
1. Generate ONLY the SQL query, no explanations
2. Use PostgreSQL syntax
3. Ensure the query is safe (no DROP, DELETE without WHERE, etc.)
4. Limit results to 100 rows by default
5. Return only the SQL code

SQL Query:"""
        
        return base_prompt
    
    def _extract_sql(self, response_text: str) -> str:
        """Extract SQL from Gemini response"""
        
        # Remove markdown code blocks
        sql = response_text.strip()
        sql = re.sub(r'^```sql\n?', '', sql)
        sql = re.sub(r'^```\n?', '', sql)
        sql = re.sub(r'\n?```$', '', sql)
        
        # Remove leading/trailing whitespace
        sql = sql.strip()
        
        # Ensure it ends with semicolon
        if not sql.endswith(';'):
            sql += ';'
        
        return sql
    
    def validate_sql(self, sql: str) -> Dict[str, Any]:
        """Validate SQL for safety"""
        
        sql_upper = sql.upper()
        
        # Check for dangerous operations
        dangerous_keywords = ['DROP', 'TRUNCATE', 'ALTER']
        for keyword in dangerous_keywords:
            if keyword in sql_upper:
                return {
                    "valid": False,
                    "error": f"Dangerous operation detected: {keyword}"
                }
        
        # Check for DELETE without WHERE
        if 'DELETE' in sql_upper and 'WHERE' not in sql_upper:
            return {
                "valid": False,
                "error": "DELETE without WHERE clause not allowed"
            }
        
        # Check for UPDATE without WHERE
        if 'UPDATE' in sql_upper and 'WHERE' not in sql_upper:
            return {
                "valid": False,
                "error": "UPDATE without WHERE clause not allowed"
            }
        
        return {"valid": True}


# Global NLP service instance
nlp_service = NLPService()
