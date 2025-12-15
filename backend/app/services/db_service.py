from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from contextlib import contextmanager
from typing import Generator, Dict, Any, Optional
import psycopg2
from psycopg2.extras import RealDictCursor

from app.core.config import settings
from app.models.models import Base


# Synchronous database engine
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=settings.DEBUG_MODE
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class DatabaseService:
    """Service for managing database connections and operations"""
    
    def __init__(self):
        self.active_connection: Optional[Dict[str, Any]] = None
    
    @contextmanager
    def get_db(self) -> Generator[Session, None, None]:
        """Get database session"""
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()
    
    def test_connection(self, host: str, port: int, database: str, username: str, password: str) -> Dict[str, Any]:
        """Test database connection"""
        try:
            conn = psycopg2.connect(
                host=host,
                port=port,
                database=database,
                user=username,
                password=password,
                connect_timeout=5
            )
            conn.close()
            return {
                "success": True,
                "message": f"Successfully connected to {database} at {host}:{port}"
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Connection failed: {str(e)}"
            }
    
    def set_active_connection(self, host: str, port: int, database: str, username: str, password: str):
        """Set active database connection"""
        self.active_connection = {
            "host": host,
            "port": port,
            "database": database,
            "username": username,
            "password": password
        }
    
    def get_active_connection(self) -> Optional[Dict[str, Any]]:
        """Get active connection details"""
        return self.active_connection
    
    def execute_query(self, sql: str, use_active: bool = True) -> Dict[str, Any]:
        """Execute SQL query and return results"""
        import time
        start_time = time.time()
        
        try:
            conn_params = self.active_connection if use_active and self.active_connection else {
                "host": settings.DB_HOST,
                "port": settings.DB_PORT,
                "database": settings.DB_NAME,
                "username": settings.DB_USER,
                "password": settings.DB_PASSWORD
            }
            
            conn = psycopg2.connect(
                host=conn_params["host"],
                port=conn_params["port"],
                database=conn_params["database"],
                user=conn_params["username"],
                password=conn_params["password"]
            )
            
            cursor = conn.cursor(cursor_factory=RealDictCursor)
            cursor.execute(sql)
            
            # Check if query returns data
            if cursor.description:
                columns = [desc[0] for desc in cursor.description]
                rows = [dict(row) for row in cursor.fetchall()]
            else:
                columns = []
                rows = []
                conn.commit()
            
            cursor.close()
            conn.close()
            
            execution_time = int((time.time() - start_time) * 1000)
            
            return {
                "status": "success",
                "columns": columns,
                "rows": rows,
                "row_count": len(rows),
                "execution_time_ms": execution_time
            }
            
        except Exception as e:
            execution_time = int((time.time() - start_time) * 1000)
            return {
                "status": "error",
                "error": str(e),
                "execution_time_ms": execution_time
            }
    
    def get_schema_metadata(self) -> Dict[str, Any]:
        """Retrieve schema metadata from connected database"""
        try:
            sql = """
                SELECT 
                    table_name,
                    column_name,
                    data_type,
                    is_nullable,
                    column_default
                FROM information_schema.columns
                WHERE table_schema = 'public'
                ORDER BY table_name, ordinal_position;
            """
            
            result = self.execute_query(sql)
            
            if result["status"] == "error":
                return result
            
            # Group columns by table
            tables = {}
            for row in result["rows"]:
                table_name = row["table_name"]
                if table_name not in tables:
                    tables[table_name] = []
                
                tables[table_name].append({
                    "column_name": row["column_name"],
                    "data_type": row["data_type"],
                    "is_nullable": row["is_nullable"] == "YES",
                    "default_value": row["column_default"]
                })
            
            schema_list = [
                {"table_name": table, "columns": cols}
                for table, cols in tables.items()
            ]
            
            return {
                "status": "success",
                "tables": schema_list,
                "total_tables": len(schema_list)
            }
            
        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }


# Global database service instance
db_service = DatabaseService()
