export interface TableData {
    columns: string[];
    rows: Record<string, any>[];
}

export interface QueryResult {
    status: string;
    columns?: string[];
    rows?: Record<string, any>[];
    row_count: number;
    execution_time_ms: number;
    error?: string;
}

export interface SchemaTable {
    table_name: string;
    columns: SchemaColumn[];
}

export interface SchemaColumn {
    column_name: string;
    data_type: string;
    is_nullable: boolean;
    default_value?: string;
}

export interface Dataset {
    id: number;
    source_type: string;
    source_name: string;
    content_preview: string;
    embedding_id?: number;
    created_at: string;
}

export interface QueryLog {
    id: number;
    user_query: string;
    generated_sql: string;
    execution_status: string;
    nlp_provider: string;
    created_at: string;
}
