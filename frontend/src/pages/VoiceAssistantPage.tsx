
import React, { useState } from 'react';
import Header from '../components/Header';
import OutputConsole from '../components/OutputConsole';
import SQLViewer from '../components/SQLViewer';
import TableRenderer from '../components/TableRenderer';
import MicrophoneRecorder from '../components/MicrophoneRecorder';
import { dbApi } from '../services/api';
import { QueryResult } from '../types';
import styles from '../styles/VoiceAssistantPage.module.css';

const VoiceAssistantPage: React.FC = () => {
    const [isRecording, setIsRecording] = useState(false);
    const [transcript, setTranscript] = useState('');
    const [generatedSQL, setGeneratedSQL] = useState('');
    const [provider, setProvider] = useState('');
    const [confidence, setConfidence] = useState(0);
    const [queryResult, setQueryResult] = useState<QueryResult | null>(null);
    const [logs, setLogs] = useState<string[]>([]);
    const [error, setError] = useState<string | null>(null);
    const [status, setStatus] = useState<'idle' | 'listening' | 'processing' | 'success' | 'error'>('idle');

    const addLog = (message: string) => {
        setLogs(prev => [...prev, `[${new Date().toLocaleTimeString()}] ${message}`]);
    };

    const handleError = (errorMsg: string) => {
        setError(errorMsg);
        setStatus('error');
        addLog(`Error: ${errorMsg}`);
    };

    const handleTranscript = async (text: string) => {
        setTranscript(text);
        setStatus('processing');
        setError(null);
        addLog(`Transcribed: "${text}"`);

        // Auto-convert to SQL
        try {
            const response = await dbApi.nlpToSQL({ query: text });
            const { generated_sql, provider, confidence } = response.data;

            setGeneratedSQL(generated_sql);
            setProvider(provider);
            setConfidence(confidence);
            addLog(`✓ SQL generated using ${provider}`);

            // Auto-execute
            await executeSQL(generated_sql);
            setStatus('success');
        } catch (error: any) {
            handleError(`Failed to process voice query: ${error.message}`);
        }
    };

    const executeSQL = async (sql: string) => {
        addLog('Executing SQL query...');

        try {
            const response = await dbApi.executeSQL({
                sql,
                use_active_connection: true
            });

            setQueryResult(response.data);
            addLog(`✓ Query executed (${response.data.row_count} rows in ${response.data.execution_time_ms}ms)`);
        } catch (error: any) {
            handleError(`Query execution failed: ${error.message}`);
        }
    };

    const recordingChangeHandler = (recording: boolean) => {
        setIsRecording(recording);
        if (recording) {
            setStatus('listening');
            setError(null);
            setTranscript('');
            setGeneratedSQL('');
            setQueryResult(null);
        } else if (status === 'listening') {
            setStatus('idle');
        }
    };

    return (
        <div className={styles.page}>
            <div className={styles.content}>
                <div className={styles.mainCard}>
                    <div className={styles.header}>
                        <h2>Voice Assistant</h2>
                        <p>Talk to your database naturally</p>
                    </div>

                    <div className={styles.voiceInterface}>
                        <MicrophoneRecorder
                            onTranscript={handleTranscript}
                            isRecording={isRecording}
                            onRecordingChange={recordingChangeHandler}
                            onError={handleError}
                        />

                        <div className={styles.statusText}>
                            {status === 'listening' && <span className={styles.statusListening}>Listening...</span>}
                            {status === 'processing' && <span className={styles.statusProcessing}>Processing Query...</span>}
                            {status === 'success' && <span className={styles.statusSuccess}>Success!</span>}
                            {status === 'error' && <span className={styles.statusError}>{error}</span>}
                            {status === 'idle' && !error && <span>Ready</span>}
                        </div>
                    </div>

                    {transcript && (
                        <div className={`${styles.transcriptBox} ${isRecording ? styles.active : ''}`}>
                            <span className={styles.transcriptLabel}>You said</span>
                            <p className={styles.transcriptText}>{transcript}</p>
                        </div>
                    )}
                </div>

                {generatedSQL && (
                    <div className={styles.resultSection}>
                        <div className={styles.sqlCard}>
                            <div className={styles.sqlHeader}>
                                <span>Generated SQL</span>
                                <span className={styles.providerBadge}>{provider} ({(confidence * 100).toFixed(0)}%)</span>
                            </div>
                            <pre className={styles.sqlContent}>{generatedSQL}</pre>
                        </div>

                        {queryResult && queryResult.status === 'success' && (
                            <div className={styles.card}>
                                <h3>Query Results</h3>
                                <TableRenderer
                                    columns={queryResult.columns || []}
                                    rows={queryResult.rows || []}
                                />
                            </div>
                        )}
                    </div>
                )}
            </div>

            <OutputConsole logs={logs} title="System Logs" />
        </div>
    );
};

export default VoiceAssistantPage;
