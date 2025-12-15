import React, { useState } from 'react';
import Header from '../components/Header';
import OutputConsole from '../components/OutputConsole';
import SQLViewer from '../components/SQLViewer';
import TableRenderer from '../components/TableRenderer';
import { dbApi } from '../services/api';
import { QueryResult } from '../types';
import styles from '../styles/ImportanceRetrieverPage.module.css';

const ImportanceRetrieverPage: React.FC = () => {
    const [query, setQuery] = useState('');
    const [generatedSQL, setGeneratedSQL] = useState('');
    const [provider, setProvider] = useState('');
    const [confidence, setConfidence] = useState(0);
    const [queryResult, setQueryResult] = useState<QueryResult | null>(null);
    const [logs, setLogs] = useState<string[]>([]);
    const [similarResults, setSimilarResults] = useState<any[]>([]);

    const addLog = (message: string) => {
        setLogs(prev => [...prev, `[${new Date().toLocaleTimeString()}] ${message}`]);
    };

    const handleNLPConversion = async () => {
        if (!query.trim()) return;

        addLog(`Processing: "${query}"`);

        try {
            const response = await dbApi.nlpToSQL({ query });
            const { generated_sql, provider, confidence } = response.data;

            setGeneratedSQL(generated_sql);
            setProvider(provider);
            setConfidence(confidence);
            addLog(`✓ SQL generated using ${provider} (${(confidence * 100).toFixed(0)}% confidence)`);
        } catch (error: any) {
            addLog(`✗ Failed to generate SQL: ${error.message}`);
        }
    };

    const handleExecuteSQL = async () => {
        if (!generatedSQL) return;

        addLog('Executing SQL query...');

        try {
            const response = await dbApi.executeSQL({
                sql: generatedSQL,
                use_active_connection: true
            });

            setQueryResult(response.data);
            addLog(`✓ Query executed successfully (${response.data.row_count} rows in ${response.data.execution_time_ms}ms)`);
        } catch (error: any) {
            addLog(`✗ Query execution failed: ${error.message}`);
        }
    };

    const handleSemanticSearch = async () => {
        if (!query.trim()) return;

        addLog('Performing semantic search...');

        try {
            const response = await dbApi.searchSimilar(query);
            setSimilarResults(response.data.results || []);
            addLog(`✓ Found ${response.data.count} similar results`);
        } catch (error: any) {
            addLog(`✗ Semantic search failed: ${error.message}`);
        }
    };

    return (
        <div className={styles.page}>
            <Header
                title="Importance Retriever"
                subtitle="Natural language to SQL with semantic search"
            />

            <div className={styles.content}>
                <div className={styles.card}>
                    <h2>Query Interface</h2>

                    <div className={styles.queryInput}>
                        <textarea
                            value={query}
                            onChange={(e) => setQuery(e.target.value)}
                            placeholder="Enter your query in natural language (e.g., 'Show all users created in the last 30 days')"
                            rows={3}
                        />
                    </div>

                    <div className={styles.actions}>
                        <button onClick={handleNLPConversion} className={styles.primaryButton}>
                            🤖 Generate SQL
                        </button>
                        <button onClick={handleSemanticSearch} className={styles.secondaryButton}>
                            🔍 Semantic Search
                        </button>
                    </div>
                </div>

                {generatedSQL && (
                    <div className={styles.card}>
                        <SQLViewer sql={generatedSQL} provider={provider} confidence={confidence} />
                        <button onClick={handleExecuteSQL} className={styles.executeButton}>
                            ▶ Execute Query
                        </button>
                    </div>
                )}

                {queryResult && queryResult.status === 'success' && (
                    <div className={styles.card}>
                        <h3>Query Results</h3>
                        <TableRenderer
                            columns={queryResult.columns || []}
                            rows={queryResult.rows || []}
                        />
                    </div>
                )}

                {similarResults.length > 0 && (
                    <div className={styles.card}>
                        <h3>Semantic Search Results</h3>
                        <div className={styles.similarResults}>
                            {similarResults.map((result, index) => (
                                <div key={index} className={styles.resultItem}>
                                    <div className={styles.similarity}>
                                        {(result.similarity * 100).toFixed(1)}% match
                                    </div>
                                    <div className={styles.resultText}>{result.text}</div>
                                    <div className={styles.resultMeta}>
                                        Type: {result.source_type} | ID: {result.source_id}
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                )}
            </div>

            <OutputConsole logs={logs} title="Retriever Logs" />
        </div>
    );
};

export default ImportanceRetrieverPage;
