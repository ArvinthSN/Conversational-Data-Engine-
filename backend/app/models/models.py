from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

from datetime import datetime

Base = declarative_base()


class DBConnection(Base):
    """Database connection configurations"""
    __tablename__ = "db_connections"
    
    id = Column(Integer, primary_key=True, index=True)
    connection_name = Column(String(255), nullable=False)
    host = Column(String(255), nullable=False)
    port = Column(Integer, nullable=False, default=5432)
    database_name = Column(String(255), nullable=False)
    username = Column(String(255), nullable=False)
    password_encrypted = Column(Text)
    is_active = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_connected_at = Column(DateTime)


class SchemaMetadata(Base):
    """Database schema information"""
    __tablename__ = "schema_metadata"
    
    id = Column(Integer, primary_key=True, index=True)
    db_connection_id = Column(Integer, ForeignKey("db_connections.id"))
    table_name = Column(String(255), nullable=False)
    column_name = Column(String(255), nullable=False)
    data_type = Column(String(100), nullable=False)
    is_nullable = Column(Boolean, default=True)
    is_primary_key = Column(Boolean, default=False)
    is_foreign_key = Column(Boolean, default=False)
    foreign_table = Column(String(255))
    column_description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Embedding(Base):
    """Vector embeddings for semantic search"""
    __tablename__ = "embeddings"
    
    id = Column(Integer, primary_key=True, index=True)
    source_type = Column(String(50), nullable=False)  # 'schema', 'dataset', 'query'
    source_id = Column(Integer)
    text_content = Column(Text, nullable=False)
    embedding = Column(JSON)  # Storing as JSON list to avoid pgvector dependency
    embedding_metadata = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)


class Dataset(Base):
    """Ingested data from various sources"""
    __tablename__ = "datasets"
    
    id = Column(Integer, primary_key=True, index=True)
    source_type = Column(String(50), nullable=False)  # 'pdf', 'text', 'url'
    source_name = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    raw_data = Column(JSON)
    embedding_id = Column(Integer, ForeignKey("embeddings.id"))
    created_at = Column(DateTime, default=datetime.utcnow)


class QueryLog(Base):
    """NLP queries, generated SQL, and execution results"""
    __tablename__ = "query_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_query = Column(Text, nullable=False)
    generated_sql = Column(Text, nullable=False)
    execution_status = Column(String(50), nullable=False)  # 'success', 'error', 'pending'
    result_data = Column(JSON)
    error_message = Column(Text)
    execution_time_ms = Column(Integer)
    nlp_provider = Column(String(50))  # 'gemini', 'openai', 'anthropic', 'fallback'
    created_at = Column(DateTime, default=datetime.utcnow)
