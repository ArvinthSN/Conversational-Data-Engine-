import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import OutputConsole from '../components/OutputConsole';
import FileUploader from '../components/FileUploader';
import { dbApi } from '../services/api';
import { Dataset } from '../types';
import styles from '../styles/DatasetCollectorPage.module.css';

const DatasetCollectorPage: React.FC = () => {
    const [logs, setLogs] = useState<string[]>([]);
    const [datasets, setDatasets] = useState<Dataset[]>([]);
    const [activeTab, setActiveTab] = useState<'pdf' | 'text' | 'url'>('pdf');
    const [textContent, setTextContent] = useState('');
    const [textName, setTextName] = useState('');
    const [urlInput, setUrlInput] = useState('');

    const addLog = (message: string) => {
        setLogs(prev => [...prev, `[${new Date().toLocaleTimeString()}] ${message}`]);
    };

    const fetchDatasets = async () => {
        try {
            const response = await dbApi.getDatasets();
            setDatasets(response.data.datasets || []);
        } catch (error) {
            console.error('Failed to fetch datasets:', error);
        }
    };

    useEffect(() => {
        fetchDatasets();
    }, []);

    const handlePDFUpload = async (file: File) => {
        addLog(`Uploading PDF: ${file.name}...`);

        try {
            const response = await dbApi.ingestPDF(file);
            addLog(`✓ ${response.data.message}`);
            fetchDatasets();
        } catch (error: any) {
            addLog(`✗ Failed to upload PDF: ${error.message}`);
        }
    };

    const handleTextSubmit = async () => {
        if (!textContent.trim() || !textName.trim()) {
            addLog('✗ Please provide both name and content');
            return;
        }

        addLog(`Ingesting text: ${textName}...`);

        try {
            const response = await dbApi.ingestText(textName, textContent);
            addLog(`✓ ${response.data.message}`);
            setTextContent('');
            setTextName('');
            fetchDatasets();
        } catch (error: any) {
            addLog(`✗ Failed to ingest text: ${error.message}`);
        }
    };

    const handleURLSubmit = async () => {
        if (!urlInput.trim()) {
            addLog('✗ Please provide a URL');
            return;
        }

        addLog(`Scraping URL: ${urlInput}...`);

        try {
            const response = await dbApi.ingestURL(urlInput);
            addLog(`✓ ${response.data.message}`);
            setUrlInput('');
            fetchDatasets();
        } catch (error: any) {
            addLog(`✗ Failed to scrape URL: ${error.message}`);
        }
    };

    return (
        <div className={styles.page}>
            <Header
                title="Dataset Collector"
                subtitle="Ingest data from multiple sources (PDF, Text, URLs)"
            />

            <div className={styles.content}>
                <div className={styles.card}>
                    <div className={styles.tabs}>
                        <button
                            className={activeTab === 'pdf' ? styles.activeTab : ''}
                            onClick={() => setActiveTab('pdf')}
                        >
                            📄 PDF Upload
                        </button>
                        <button
                            className={activeTab === 'text' ? styles.activeTab : ''}
                            onClick={() => setActiveTab('text')}
                        >
                            📝 Text Input
                        </button>
                        <button
                            className={activeTab === 'url' ? styles.activeTab : ''}
                            onClick={() => setActiveTab('url')}
                        >
                            🌐 URL Scraping
                        </button>
                    </div>

                    <div className={styles.tabContent}>
                        {activeTab === 'pdf' && (
                            <FileUploader
                                onFileSelect={handlePDFUpload}
                                acceptedTypes=".pdf"
                                label="Upload PDF File"
                            />
                        )}

                        {activeTab === 'text' && (
                            <div className={styles.textForm}>
                                <input
                                    type="text"
                                    placeholder="Dataset name"
                                    value={textName}
                                    onChange={(e) => setTextName(e.target.value)}
                                    className={styles.input}
                                />
                                <textarea
                                    placeholder="Enter your text content here..."
                                    value={textContent}
                                    onChange={(e) => setTextContent(e.target.value)}
                                    rows={8}
                                    className={styles.textarea}
                                />
                                <button onClick={handleTextSubmit} className={styles.submitButton}>
                                    Submit Text
                                </button>
                            </div>
                        )}

                        {activeTab === 'url' && (
                            <div className={styles.urlForm}>
                                <input
                                    type="url"
                                    placeholder="https://example.com"
                                    value={urlInput}
                                    onChange={(e) => setUrlInput(e.target.value)}
                                    className={styles.input}
                                />
                                <button onClick={handleURLSubmit} className={styles.submitButton}>
                                    Scrape URL
                                </button>
                            </div>
                        )}
                    </div>
                </div>

                <div className={styles.card}>
                    <div className={styles.datasetsHeader}>
                        <h3>Ingested Datasets ({datasets.length})</h3>
                        <button onClick={fetchDatasets} className={styles.refreshButton}>
                            ↻ Refresh
                        </button>
                    </div>

                    <div className={styles.datasetList}>
                        {datasets.map((dataset) => (
                            <div key={dataset.id} className={styles.datasetItem}>
                                <div className={styles.datasetType}>{dataset.source_type.toUpperCase()}</div>
                                <div className={styles.datasetInfo}>
                                    <div className={styles.datasetName}>{dataset.source_name}</div>
                                    <div className={styles.datasetPreview}>{dataset.content_preview}</div>
                                    <div className={styles.datasetMeta}>
                                        ID: {dataset.id} | Embedding: {dataset.embedding_id || 'N/A'} |
                                        {new Date(dataset.created_at).toLocaleString()}
                                    </div>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            </div>

            <OutputConsole logs={logs} title="Ingestion Logs" />
        </div>
    );
};

export default DatasetCollectorPage;
