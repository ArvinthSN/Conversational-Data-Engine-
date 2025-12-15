import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import OutputConsole from '../components/OutputConsole';
import { dbApi } from '../services/api';
import { SchemaTable } from '../types';
import styles from '../styles/SchemaDesignerPage.module.css';

const SchemaDesignerPage: React.FC = () => {
    const [schema, setSchema] = useState<SchemaTable[]>([]);
    const [logs, setLogs] = useState<string[]>([]);
    const [loading, setLoading] = useState(false);
    const [selectedTable, setSelectedTable] = useState<string | null>(null);

    const addLog = (message: string) => {
        setLogs(prev => [...prev, `[${new Date().toLocaleTimeString()}] ${message}`]);
    };

    const fetchSchema = async () => {
        setLoading(true);
        addLog('Fetching database schema...');

        try {
            const response = await dbApi.getSchema();
            setSchema(response.data.tables || []);
            addLog(`✓ Loaded ${response.data.total_tables} tables`);
        } catch (error: any) {
            addLog(`✗ Failed to load schema: ${error.message}`);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchSchema();
    }, []);

    const getSelectedTableData = () => {
        return schema.find(t => t.table_name === selectedTable);
    };

    return (
        <div className={styles.page}>
            <Header
                title="Schema Designer"
                subtitle="Explore your database structure and metadata"
            />

            <div className={styles.content}>
                <div className={styles.schemaContainer}>
                    <div className={styles.tableList}>
                        <div className={styles.tableListHeader}>
                            <h3>Tables ({schema.length})</h3>
                            <button onClick={fetchSchema} className={styles.refreshButton}>
                                ↻ Refresh
                            </button>
                        </div>

                        {loading ? (
                            <div className={styles.loading}>Loading...</div>
                        ) : (
                            <ul className={styles.tables}>
                                {schema.map((table) => (
                                    <li
                                        key={table.table_name}
                                        className={selectedTable === table.table_name ? styles.active : ''}
                                        onClick={() => setSelectedTable(table.table_name)}
                                    >
                                        <span className={styles.tableIcon}>📊</span>
                                        {table.table_name}
                                        <span className={styles.columnCount}>({table.columns.length})</span>
                                    </li>
                                ))}
                            </ul>
                        )}
                    </div>

                    <div className={styles.tableDetails}>
                        {selectedTable ? (
                            <>
                                <h3>{selectedTable}</h3>
                                <table className={styles.columnsTable}>
                                    <thead>
                                        <tr>
                                            <th>Column Name</th>
                                            <th>Data Type</th>
                                            <th>Nullable</th>
                                            <th>Default</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        {getSelectedTableData()?.columns.map((column, index) => (
                                            <tr key={index}>
                                                <td className={styles.columnName}>{column.column_name}</td>
                                                <td>{column.data_type}</td>
                                                <td>{column.is_nullable ? 'Yes' : 'No'}</td>
                                                <td>{column.default_value || '-'}</td>
                                            </tr>
                                        ))}
                                    </tbody>
                                </table>
                            </>
                        ) : (
                            <div className={styles.emptyState}>
                                Select a table to view its schema
                            </div>
                        )}
                    </div>
                </div>
            </div>

            <OutputConsole logs={logs} title="Schema Logs" />
        </div>
    );
};

export default SchemaDesignerPage;
