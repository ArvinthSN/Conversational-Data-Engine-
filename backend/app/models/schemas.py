from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# Database Connection Schemas
class DBConnectionCreate(BaseModel):
    host: str
    port: int = 5432
    database_name: str
    username: str
    password: str


class DBConnectionResponse(BaseModel):
    id: int
    connection_name: str
    host: str
    port: int
    database_name: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


# NLP to SQL Schemas
class NLPToSQLRequest(BaseModel):
    query: str = Field(..., description="Natural language query")
    schema_context: Optional[str] = None


class NLPToSQLResponse(BaseModel):
    generated_sql: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    provider: str
    explanation: Optional[str] = None


# SQL Execution Schemas
class SQLExecuteRequest(BaseModel):
    sql: str
    use_active_connection: bool = True


class SQLExecuteResponse(BaseModel):
    status: str
    columns: Optional[List[str]] = None
    rows: Optional[List[Dict[str, Any]]] = None
    row_count: int = 0
    execution_time_ms: int
    error: Optional[str] = None


# Schema Metadata Schemas
class SchemaMetadataResponse(BaseModel):
    table_name: str
    columns: List[Dict[str, Any]]


class SchemaListResponse(BaseModel):
    tables: List[SchemaMetadataResponse]
    total_tables: int


# Dataset Ingestion Schemas
class DatasetIngestRequest(BaseModel):
    source_name: str
    content: Optional[str] = None


class DatasetIngestResponse(BaseModel):
    id: int
    source_type: str
    source_name: str
    embedding_id: Optional[int] = None
    status: str
    message: str


# Voice Processing Schemas
class VoiceRequest(BaseModel):
    audio_data: str  # Base64 encoded audio
    format: str = "wav"


class VoiceResponse(BaseModel):
    transcription: str
    generated_sql: Optional[str] = None
    provider: str


# Query Log Schemas
class QueryLogResponse(BaseModel):
    id: int
    user_query: str
    generated_sql: str
    execution_status: str
    nlp_provider: str
    created_at: datetime
    
    class Config:
        from_attributes = True


# Generic Response
class MessageResponse(BaseModel):
    message: str
    status: str = "success"
    data: Optional[Dict[str, Any]] = None
