from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.models import Embedding
from app.services.db_service import db_service


class EmbeddingService:
    """Service for generating and managing text embeddings"""
    
    def __init__(self):
        # Load embedding model (all-MiniLM-L6-v2 produces 384-dimensional vectors)
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
        self.dimension = settings.EMBEDDING_DIMENSION
    
    def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding vector for text"""
        embedding = self.model.encode(text)
        return embedding.tolist()
    
    def store_embedding(
        self, 
        text: str, 
        source_type: str, 
        source_id: Optional[int] = None,
        embedding_metadata: Optional[Dict[str, Any]] = None
    ) -> int:
        """Generate and store embedding in database"""
        
        # Generate embedding
        embedding_vector = self.generate_embedding(text)
        
        # Store in database
        with db_service.get_db() as db:
            embedding = Embedding(
                source_type=source_type,
                source_id=source_id,
                text_content=text,
                embedding=embedding_vector,
                embedding_metadata=embedding_metadata
            )
            db.add(embedding)
            db.commit()
            db.refresh(embedding)
            return embedding.id
    
    def find_similar(
        self, 
        query_text: str, 
        source_type: Optional[str] = None,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """Find similar embeddings using cosine similarity"""
        
        # Generate query embedding
        query_embedding = self.generate_embedding(query_text)
        
        # Query database for similar embeddings
        with db_service.get_db() as db:
            # Build query
            query = db.query(Embedding)
            
            if source_type:
                query = query.filter(Embedding.source_type == source_type)
            
            # Get all embeddings (in production, use pgvector's similarity operators)
            embeddings = query.all()
            
            # Calculate cosine similarity
            results = []
            for emb in embeddings:
                similarity = self._cosine_similarity(query_embedding, emb.embedding)
                results.append({
                    "id": emb.id,
                    "text": emb.text_content,
                    "source_type": emb.source_type,
                    "source_id": emb.source_id,
                    "similarity": similarity,
                    "metadata": emb.embedding_metadata
                })
            
            # Sort by similarity and return top results
            results.sort(key=lambda x: x["similarity"], reverse=True)
            return results[:limit]
    
    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """Calculate cosine similarity between two vectors"""
        vec1_np = np.array(vec1)
        vec2_np = np.array(vec2)
        
        dot_product = np.dot(vec1_np, vec2_np)
        norm1 = np.linalg.norm(vec1_np)
        norm2 = np.linalg.norm(vec2_np)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return float(dot_product / (norm1 * norm2))
    
    def batch_generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        embeddings = self.model.encode(texts)
        return [emb.tolist() for emb in embeddings]
    
    def embed_schema_metadata(self, schema_data: List[Dict[str, Any]]) -> int:
        """Generate embeddings for schema metadata"""
        
        count = 0
        for table_info in schema_data:
            table_name = table_info["table_name"]
            columns = table_info.get("columns", [])
            
            # Create text representation of schema
            schema_text = f"Table: {table_name}\nColumns: "
            schema_text += ", ".join([
                f"{col['column_name']} ({col['data_type']})"
                for col in columns
            ])
            
            # Store embedding
            self.store_embedding(
                text=schema_text,
                source_type="schema",
                embedding_metadata={"table_name": table_name, "column_count": len(columns)}
            )
            count += 1
        
        return count


# Global embedding service instance
embedding_service = EmbeddingService()
