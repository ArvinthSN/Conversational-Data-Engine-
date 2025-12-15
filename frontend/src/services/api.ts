import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export interface DBConnectionRequest {
    host: string;
    port: number;
    database_name: string;
    username: string;
    password: string;
}

export interface NLPToSQLRequest {
    query: string;
    schema_context?: string;
}

export interface SQLExecuteRequest {
    sql: string;
    use_active_connection: boolean;
}

export const dbApi = {
    // Database connection
    connectDB: (data: DBConnectionRequest) => api.post('/connect-db', data),
    getConnectionStatus: () => api.get('/connection-status'),

    // Schema
    getSchema: () => api.get('/schema'),

    // NLP to SQL
    nlpToSQL: (data: NLPToSQLRequest) => api.post('/nlp-to-sql', data),

    // SQL execution
    executeSQL: (data: SQLExecuteRequest) => api.post('/execute-sql', data),

    // Data ingestion
    ingestPDF: (file: File) => {
        const formData = new FormData();
        formData.append('file', file);
        return api.post('/ingest/pdf', formData, {
            headers: { 'Content-Type': 'multipart/form-data' }
        });
    },

    ingestText: (source_name: string, content: string) =>
        api.post('/ingest/text', { source_name, content }),

    ingestURL: (url: string) =>
        api.post('/ingest/url', { source_name: url }),

    getDatasets: (source_type?: string, limit = 50) =>
        api.get('/datasets', { params: { source_type, limit } }),

    // Semantic search
    searchSimilar: (query: string, source_type?: string, limit = 5) =>
        api.post('/search/similar', null, { params: { query, source_type, limit } }),

    // Query logs
    getQueryLogs: (limit = 20) => api.get('/query-logs', { params: { limit } }),
};

export default api;
