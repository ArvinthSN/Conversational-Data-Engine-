import React from 'react';
import Header from '../components/Header';
import styles from '../styles/HomePage.module.css';

const HomePage: React.FC = () => {
    return (
        <div className={styles.page}>
            <Header
                title="Data Engine"
                subtitle="AI-Powered Natural Language to SQL Database Engine"
            />

            <div className={styles.content}>
                <div className={styles.card}>
                    <div className={styles.cardIcon}>⚡</div>
                    <h2>Welcome to Talk To Database Engine</h2>
                    <p>Transform natural language into powerful SQL queries with AI.</p>
                </div>

                <div className={styles.features}>
                    <div className={styles.feature}>
                        <div className={styles.featureIcon}>🔌</div>
                        <h3>Database Connection</h3>
                        <p>Connect to any PostgreSQL database instantly</p>
                    </div>

                    <div className={styles.feature}>
                        <div className={styles.featureIcon}>🤖</div>
                        <h3>AI-Powered NLP</h3>
                        <p>Convert natural language to SQL using Gemini AI</p>
                    </div>

                    <div className={styles.feature}>
                        <div className={styles.featureIcon}>📊</div>
                        <h3>Schema Explorer</h3>
                        <p>Visualize and understand your database structure</p>
                    </div>

                    <div className={styles.feature}>
                        <div className={styles.featureIcon}>🔍</div>
                        <h3>Semantic Search</h3>
                        <p>Find relevant data using vector embeddings</p>
                    </div>

                    <div className={styles.feature}>
                        <div className={styles.featureIcon}>📚</div>
                        <h3>Data Ingestion</h3>
                        <p>Import from PDFs, text files, and URLs</p>
                    </div>

                    <div className={styles.feature}>
                        <div className={styles.featureIcon}>🎤</div>
                        <h3>Voice Assistant</h3>
                        <p>Query your database using voice commands</p>
                    </div>
                </div>

                <div className={styles.instructions}>
                    <h3>Getting Started</h3>
                    <ol>
                        <li>Connect to your PostgreSQL database using the <strong>DB Connection</strong> page</li>
                        <li>Explore your schema with the <strong>Schema Designer</strong></li>
                        <li>Use natural language to query your data</li>
                        <li>Leverage AI-powered semantic search with the <strong>Importance Retriever</strong></li>
                        <li>Ingest external data through the <strong>Dataset Collector</strong></li>
                        <li>Try the <strong>Voice Assistant</strong> for hands-free querying</li>
                    </ol>
                </div>
            </div>
        </div>
    );
};

export default HomePage;
