import React, { useEffect, useRef } from 'react';
import styles from '../styles/OutputConsole.module.css';

interface OutputConsoleProps {
    logs: string[];
    title?: string;
}

const OutputConsole: React.FC<OutputConsoleProps> = ({ logs, title = 'Output Console' }) => {
    const consoleRef = useRef<HTMLDivElement>(null);

    useEffect(() => {
        if (consoleRef.current) {
            consoleRef.current.scrollTop = consoleRef.current.scrollHeight;
        }
    }, [logs]);

    return (
        <div className={styles.console}>
            <div className={styles.consoleHeader}>{title}</div>
            <div className={styles.consoleBody} ref={consoleRef}>
                {logs.length === 0 ? (
                    <div className={styles.emptyState}>No output yet...</div>
                ) : (
                    logs.map((log, index) => (
                        <div key={index} className={styles.logLine}>
                            <span className={styles.prompt}>→</span> {log}
                        </div>
                    ))
                )}
            </div>
        </div>
    );
};

export default OutputConsole;
