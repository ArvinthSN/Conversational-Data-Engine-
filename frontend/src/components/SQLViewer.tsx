import React from 'react';
import styles from '../styles/SQLViewer.module.css';

interface SQLViewerProps {
    sql: string;
    provider?: string;
    confidence?: number;
}

const SQLViewer: React.FC<SQLViewerProps> = ({ sql, provider, confidence }) => {
    return (
        <div className={styles.sqlViewer}>
            <div className={styles.header}>
                <span className={styles.title}>Generated SQL</span>
                {provider && (
                    <span className={styles.provider}>
                        Provider: {provider} {confidence && `(${(confidence * 100).toFixed(0)}%)`}
                    </span>
                )}
            </div>
            <pre className={styles.sqlCode}>
                <code>{sql || 'No SQL generated yet...'}</code>
            </pre>
        </div>
    );
};

export default SQLViewer;
