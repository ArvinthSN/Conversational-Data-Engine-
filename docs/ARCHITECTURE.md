# System Architecture - Talk To Database Engine

## Overview

The Talk To Database Engine is a three-tier application that enables natural language interaction with PostgreSQL databases through AI-powered query generation, semantic search, and voice commands.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        FRONTEND LAYER                        │
│                   (React + TypeScript)                       │
├─────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │   Home   │  │ DB Conn  │  │  Schema  │  │Retriever │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────────┐ │
│  │ Datasets │  │  Voice   │  │  Reusable Components     │ │
│  └──────────┘  └──────────┘  └──────────────────────────┘ │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/REST API (Axios)
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      BACKEND LAYER                           │
│                        (FastAPI)                             │
├─────────────────────────────────────────────────────────────┤
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐ │
│  │  NLP Service   │  │  DB Service    │  │Embed Service │ │
│  │  (Gemini AI)   │  │  (PostgreSQL)  │  │(Transformers)│ │
│  └────────────────┘  └────────────────┘  └──────────────┘ │
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐ │
│  │Ingest Service  │  │ SQL Executor   │  │  API Routes  │ │
│  │(PDF/Text/URL)  │  │  & Validator   │  │   (8 EPs)    │ │
│  └────────────────┘  └────────────────┘  └──────────────┘ │
└────────────────────────┬────────────────────────────────────┘
                         │ SQL + Vector Queries
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      DATABASE LAYER                          │
│                  (PostgreSQL + pgvector)                     │
├─────────────────────────────────────────────────────────────┤
│  ┌────────────┐  ┌────────────┐  ┌────────────┐           │
│  │ embeddings │  │  datasets  │  │query_logs  │           │
│  │ (vector)   │  │            │  │            │           │
│  └────────────┘  └────────────┘  └────────────┘           │
│  ┌────────────┐  ┌──────────────────────────────────────┐ │
│  │schema_meta │  │     pgvector extension               │ │
│  │   data     │  │  (384-dim vector similarity search)  │ │
│  └────────────┘  └──────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. Natural Language to SQL Pipeline

```
User Input (Text/Voice)
  ↓
[Frontend] Capture query
  ↓
[API] POST /api/nlp-to-sql
  ↓
[NLP Service] 
  ├→ Gemini API (if key available)
  └→ Fallback pattern matcher
  ↓
[SQL Validator] Safety checks
  ↓
[Response] Generated SQL + confidence
  ↓
[Frontend] Display SQL
  ↓
[User] Review & Execute
  ↓
[API] POST /api/execute-sql
  ↓
[DB Service] Execute query
  ↓
[Response] Results (columns + rows)
  ↓
[Frontend] Render table
```

### 2. Data Ingestion Pipeline

```
File Upload (PDF/Text) or URL
  ↓
[Frontend] Upload file/text
  ↓
[API] POST /api/ingest/{type}
  ↓
[Ingest Service]
  ├→ Extract text (PyPDF2/BeautifulSoup)
  └→ Clean & process
  ↓
[Embedding Service]
  ├→ Generate 384-dim vector (SentenceTransformers)
  └→ Store in embeddings table
  ↓
[Database] Store dataset + embedding
  ↓
[Response] Confirmation + IDs
```

### 3. Semantic Search Pipeline

```
Search Query
  ↓
[API] POST /api/search/similar
  ↓
[Embedding Service] Generate query embedding
  ↓
[Database] pgvector cosine similarity
  ↓
SELECT * FROM embeddings
ORDER BY embedding <=> query_vector
LIMIT 5
  ↓
[Response] Top N similar results
  ↓
[Frontend] Display with similarity scores
```

## Component Details

### Frontend Components

**Pages (6)**
- HomePage: Landing page with features overview
- DBConnectionPage: Database connection manager
- SchemaDesignerPage: Schema explorer
- ImportanceRetrieverPage: NLP query interface
- DatasetCollectorPage: Data ingestion UI
- VoiceAssistantPage: Voice command interface

**Reusable Components (7)**
- Sidebar: Navigation with icons
- Header: Page titles
- OutputConsole: Terminal-style logs
- SQLViewer: Syntax-highlighted SQL display
- TableRenderer: Dynamic result tables
- FileUploader: Drag-and-drop file upload
- MicrophoneRecorder: Voice recording with Web Speech API

### Backend Services

**NLP Service**
- Primary: Google Gemini Pro API
- Fallback: Pattern-based SQL generator
- SQL validation & safety checks
- Confidence scoring

**Database Service**
- Connection pooling
- Query execution with error handling
- Schema metadata extraction
- Transaction management

**Embedding Service**
- Model: all-MiniLM-L6-v2 (384 dimensions)
- Batch embedding generation
- Cosine similarity search
- Schema metadata embedding

**Ingest Service**
- PDF text extraction (PyPDF2)
- URL scraping (BeautifulSoup)
- Plain text processing
- Automatic embedding generation

### Database Schema

**embeddings**
- Stores 384-dimensional vectors
- Source tracking (type + ID)
- Metadata in JSONB
- IVFFlat index for fast similarity search

**datasets**
- Ingested content storage
- Links to embeddings
- Source metadata (PDF/text/URL)

**query_logs**
- NLP query history
- Generated SQL tracking
- Execution results
- Provider metadata (Gemini/fallback)

**schema_metadata**
- Database schema information
- Table/column descriptions
- Data types and constraints

## Security Model

### SQL Safety
- Whitelist-based validation
- Blocked operations: DROP, TRUNCATE, ALTER
- Required WHERE clause for DELETE/UPDATE
- Query length limits

### Authentication
- Environment-based configuration
- API key encryption (future)
- CORS restrictions
- Input sanitization

### Data Privacy
- No query logging of sensitive data
- Credential isolation (.env files)
- Secure database connections

## Scalability Considerations

### Performance Optimizations
- Connection pooling for database
- Indexed vector searches (IVFFlat)
- Batch embedding generation
- Query result pagination

### Horizontal Scaling
- Stateless FastAPI backend
- Database read replicas
- CDN for frontend assets
- Load balancing ready

### Future Enhancements
- Redis caching layer
- Async query processing
- Multi-tenant support
- Distributed embeddings

## Technology Choices

### Why Gemini API?
- Free tier with generous limits
- Strong NLP capabilities
- Low latency
- Easy integration

### Why pgvector?
- Native PostgreSQL extension
- Efficient similarity search
- Production-ready
- Active community

### Why FastAPI?
- High performance (async)
- Auto-generated OpenAPI docs
- Type safety with Pydantic
- Modern Python framework

### Why React + TypeScript?
- Type safety
- Component reusability
- Large ecosystem
- Developer experience

## Deployment Architecture

```
Production Setup:

Frontend → Vercel/Netlify
Backend → Docker + AWS EC2/GCP
Database → Managed PostgreSQL (RDS/Cloud SQL)
Embeddings → Pinecone/Weaviate (optional)
```

## Monitoring & Logging

- Query execution metrics
- API response times
- Error tracking
- NLP confidence scores
- Vector search performance

---

**Last Updated**: 2025-12-12
**Version**: 1.0.0
