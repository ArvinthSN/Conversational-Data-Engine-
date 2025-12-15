from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List

from app.core.config import settings
from app.models.schemas import *
from app.services.db_service import db_service
from app.services.nlp_service import nlp_service
from app.services.embedding_service import embedding_service
from app.services.ingest_service import ingest_service
from app.models.models import QueryLog


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered Natural Language to SQL Database Engine",
)

# Startup event to create tables
@app.on_event("startup")
async def startup_event():
    from app.services.db_service import engine
    from app.models.models import Base
    from sqlalchemy import text
    
    # Create tables
    Base.metadata.create_all(bind=engine)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


# ========== Database Connection Endpoints ==========

@app.post("/api/connect-db", response_model=MessageResponse)
async def connect_database(request: DBConnectionCreate):
    """Test and establish database connection"""
    result = db_service.test_connection(
        host=request.host,
        port=request.port,
        database=request.database_name,
        username=request.username,
        password=request.password
    )
    
    if result["success"]:
        db_service.set_active_connection(
            host=request.host,
            port=request.port,
            database=request.database_name,
            username=request.username,
            password=request.password
        )
        return MessageResponse(
            message=result["message"],
            status="success",
            data={"connected": True}
        )
    else:
        raise HTTPException(status_code=400, detail=result["message"])


@app.get("/api/connection-status")
async def get_connection_status():
    """Get active connection status"""
    conn = db_service.get_active_connection()
    if conn:
        return {
            "connected": True,
            "host": conn["host"],
            "database": conn["database"]
        }
    return {"connected": False}


# ========== Schema Endpoints ==========

@app.get("/api/schema")
async def get_schema():
    """Retrieve database schema metadata"""
    result = db_service.get_schema_metadata()
    
    if result["status"] == "error":
        raise HTTPException(status_code=500, detail=result["error"])
    
    return result


# ========== NLP to SQL Endpoints ==========

@app.post("/api/nlp-to-sql", response_model=NLPToSQLResponse)
async def convert_nlp_to_sql(request: NLPToSQLRequest):
    """Convert natural language query to SQL"""
    result = nlp_service.text_to_sql(
        user_query=request.query,
        schema_context=request.schema_context
    )
    
    if not result["success"]:
        raise HTTPException(status_code=500, detail=result.get("error", "Failed to generate SQL"))
    
    # Validate SQL
    validation = nlp_service.validate_sql(result["generated_sql"])
    if not validation["valid"]:
        raise HTTPException(status_code=400, detail=validation["error"])
    
    return NLPToSQLResponse(
        generated_sql=result["generated_sql"],
        confidence=result["confidence"],
        provider=result["provider"],
        explanation=result.get("explanation")
    )


# ========== SQL Execution Endpoints ==========

@app.post("/api/execute-sql", response_model=SQLExecuteResponse)
async def execute_sql(request: SQLExecuteRequest):
    """Execute SQL query and return results"""
    
    # Validate SQL first
    validation = nlp_service.validate_sql(request.sql)
    if not validation["valid"]:
        raise HTTPException(status_code=400, detail=validation["error"])
    
    result = db_service.execute_query(
        sql=request.sql,
        use_active=request.use_active_connection
    )
    
    return SQLExecuteResponse(**result)


# ========== Data Ingestion Endpoints ==========

@app.post("/api/ingest/pdf", response_model=DatasetIngestResponse)
async def ingest_pdf(file: UploadFile = File(...)):
    """Ingest PDF file"""
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    content = await file.read()
    result = ingest_service.ingest_pdf(content, file.filename)
    
    if result.get("status") == "error":
        raise HTTPException(status_code=500, detail=result["message"])
    
    return DatasetIngestResponse(**result)


@app.post("/api/ingest/text", response_model=DatasetIngestResponse)
async def ingest_text(request: DatasetIngestRequest):
    """Ingest plain text"""
    if not request.content:
        raise HTTPException(status_code=400, detail="Content is required")
    
    result = ingest_service.ingest_text(request.content, request.source_name)
    
    if result.get("status") == "error":
        raise HTTPException(status_code=500, detail=result["message"])
    
    return DatasetIngestResponse(**result)


@app.post("/api/ingest/url", response_model=DatasetIngestResponse)
async def ingest_url(request: DatasetIngestRequest):
    """Scrape and ingest URL content"""
    if not request.source_name:
        raise HTTPException(status_code=400, detail="URL is required in source_name")
    
    result = ingest_service.ingest_url(request.source_name)
    
    if result.get("status") == "error":
        raise HTTPException(status_code=500, detail=result["message"])
    
    return DatasetIngestResponse(**result)


@app.get("/api/datasets")
async def get_datasets(source_type: Optional[str] = None, limit: int = 50):
    """Retrieve ingested datasets"""
    datasets = ingest_service.get_datasets(source_type, limit)
    return {"datasets": datasets, "count": len(datasets)}


# ========== Semantic Search Endpoints ==========

@app.post("/api/search/similar")
async def search_similar(query: str, source_type: Optional[str] = None, limit: int = 5):
    """Find similar content using embeddings"""
    results = embedding_service.find_similar(query, source_type, limit)
    return {"results": results, "count": len(results)}


# ========== Query Logs Endpoints ==========

@app.get("/api/query-logs")
async def get_query_logs(limit: int = 20):
    """Retrieve recent query logs"""
    with db_service.get_db() as db:
        logs = db.query(QueryLog).order_by(QueryLog.created_at.desc()).limit(limit).all()
        return {
            "logs": [
                {
                    "id": log.id,
                    "user_query": log.user_query,
                    "generated_sql": log.generated_sql,
                    "execution_status": log.execution_status,
                    "nlp_provider": log.nlp_provider,
                    "created_at": log.created_at.isoformat()
                }
                for log in logs
            ]
        }



@app.get("/api/debug-config")
async def debug_config():
    """Debug configuration"""
    return {
        "gemini_key_configured": bool(settings.GEMINI_API_KEY),
        "gemini_key_prefix": settings.GEMINI_API_KEY[:5] if settings.GEMINI_API_KEY else None,
        "database_url": settings.DATABASE_URL.replace("2626", "****") if settings.DATABASE_URL else None
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.BACKEND_HOST, port=settings.BACKEND_PORT)
