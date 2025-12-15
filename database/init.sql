-- Talk To Database Engine - Database Initialization Script
-- PostgreSQL 12+ with pgvector extension

-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Drop existing tables if they exist (for clean reinstall)
DROP TABLE IF EXISTS query_logs CASCADE;
DROP TABLE IF EXISTS datasets CASCADE;
DROP TABLE IF EXISTS schema_metadata CASCADE;
DROP TABLE IF EXISTS embeddings CASCADE;
DROP TABLE IF EXISTS db_connections CASCADE;

-- Table: db_connections
-- Stores database connection configurations
CREATE TABLE db_connections (
    id SERIAL PRIMARY KEY,
    connection_name VARCHAR(255) NOT NULL,
    host VARCHAR(255) NOT NULL,
    port INTEGER NOT NULL DEFAULT 5432,
    database_name VARCHAR(255) NOT NULL,
    username VARCHAR(255) NOT NULL,
    password_encrypted TEXT,
    is_active BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_connected_at TIMESTAMP
);

-- Table: schema_metadata
-- Stores database schema information
CREATE TABLE schema_metadata (
    id SERIAL PRIMARY KEY,
    db_connection_id INTEGER REFERENCES db_connections(id),
    table_name VARCHAR(255) NOT NULL,
    column_name VARCHAR(255) NOT NULL,
    data_type VARCHAR(100) NOT NULL,
    is_nullable BOOLEAN DEFAULT true,
    is_primary_key BOOLEAN DEFAULT false,
    is_foreign_key BOOLEAN DEFAULT false,
    foreign_table VARCHAR(255),
    column_description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table: embeddings
-- Stores vector embeddings for semantic search (384 dimensions for all-MiniLM-L6-v2)
CREATE TABLE embeddings (
    id SERIAL PRIMARY KEY,
    source_type VARCHAR(50) NOT NULL, -- 'schema', 'dataset', 'query'
    source_id INTEGER,
    text_content TEXT NOT NULL,
    embedding vector(384) NOT NULL,
    metadata JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table: datasets
-- Stores ingested data from various sources
CREATE TABLE datasets (
    id SERIAL PRIMARY KEY,
    source_type VARCHAR(50) NOT NULL, -- 'pdf', 'text', 'url'
    source_name VARCHAR(500) NOT NULL,
    content TEXT NOT NULL,
    raw_data JSONB,
    embedding_id INTEGER REFERENCES embeddings(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table: query_logs
-- Stores NLP queries, generated SQL, and execution results
CREATE TABLE query_logs (
    id SERIAL PRIMARY KEY,
    user_query TEXT NOT NULL,
    generated_sql TEXT NOT NULL,
    execution_status VARCHAR(50) NOT NULL, -- 'success', 'error', 'pending'
    result_data JSONB,
    error_message TEXT,
    execution_time_ms INTEGER,
    nlp_provider VARCHAR(50), -- 'gemini', 'openai', 'anthropic', 'fallback'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for performance
CREATE INDEX idx_embeddings_source ON embeddings(source_type, source_id);
CREATE INDEX idx_embeddings_vector ON embeddings USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);
CREATE INDEX idx_schema_metadata_table ON schema_metadata(table_name);
CREATE INDEX idx_query_logs_created ON query_logs(created_at DESC);
CREATE INDEX idx_datasets_source ON datasets(source_type);

-- Insert sample connection for testing
INSERT INTO db_connections (connection_name, host, port, database_name, username, is_active)
VALUES ('Local PostgreSQL', 'localhost', 5432, 'talk_to_db_engine', 'postgres', true);

-- Create a sample schema metadata entry
INSERT INTO schema_metadata (db_connection_id, table_name, column_name, data_type, is_nullable, is_primary_key, column_description)
VALUES 
(1, 'query_logs', 'id', 'integer', false, true, 'Primary key for query logs'),
(1, 'query_logs', 'user_query', 'text', false, false, 'Natural language query from user'),
(1, 'query_logs', 'generated_sql', 'text', false, false, 'Generated SQL from NLP engine'),
(1, 'query_logs', 'created_at', 'timestamp', false, false, 'Timestamp when query was created');

-- Grant permissions (adjust username as needed)
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO postgres;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO postgres;

-- Display success message
SELECT 'Database initialized successfully! pgvector extension enabled.' AS status;
