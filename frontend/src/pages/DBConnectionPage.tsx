import React, { useState } from 'react';
import Header from '../components/Header';
import OutputConsole from '../components/OutputConsole';
import { dbApi } from '../services/api';
import styles from '../styles/DBConnectionPage.module.css';

const DBConnectionPage: React.FC = () => {
    const [formData, setFormData] = useState({
        host: 'localhost',
        port: 5432,
        database_name: 'talk_to_db_engine',
        username: 'postgres',
        password: ''
    });

    const [logs, setLogs] = useState<string[]>([]);
    const [isConnected, setIsConnected] = useState(false);

    const addLog = (message: string) => {
        setLogs(prev => [...prev, `[${new Date().toLocaleTimeString()}] ${message}`]);
    };

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        addLog('Attempting to connect to database...');

        try {
            const response = await dbApi.connectDB(formData);
            addLog(`✓ ${response.data.message}`);
            setIsConnected(true);
        } catch (error: any) {
            addLog(`✗ Connection failed: ${error.response?.data?.detail || error.message}`);
            setIsConnected(false);
        }
    };

    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: name === 'port' ? parseInt(value) : value
        }));
    };

    return (
        <div className={styles.page}>
            <Header
                title="Local DB Connection"
                subtitle="Connect to your PostgreSQL database"
            />

            <div className={styles.content}>
                <div className={styles.card}>
                    <h2>Database Configuration</h2>

                    <form onSubmit={handleSubmit} className={styles.form}>
                        <div className={styles.formGroup}>
                            <label>Host</label>
                            <input
                                type="text"
                                name="host"
                                value={formData.host}
                                onChange={handleChange}
                                required
                            />
                        </div>

                        <div className={styles.formGroup}>
                            <label>Port</label>
                            <input
                                type="number"
                                name="port"
                                value={formData.port}
                                onChange={handleChange}
                                required
                            />
                        </div>

                        <div className={styles.formGroup}>
                            <label>Database Name</label>
                            <input
                                type="text"
                                name="database_name"
                                value={formData.database_name}
                                onChange={handleChange}
                                required
                            />
                        </div>

                        <div className={styles.formGroup}>
                            <label>Username</label>
                            <input
                                type="text"
                                name="username"
                                value={formData.username}
                                onChange={handleChange}
                                required
                            />
                        </div>

                        <div className={styles.formGroup}>
                            <label>Password</label>
                            <input
                                type="password"
                                name="password"
                                value={formData.password}
                                onChange={handleChange}
                                required
                            />
                        </div>

                        <button type="submit" className={styles.connectButton}>
                            {isConnected ? '✓ Connected' : 'Connect to Database'}
                        </button>
                    </form>

                    {isConnected && (
                        <div className={styles.statusBadge}>
                            <span className={styles.statusIndicator}>●</span>
                            Connected to {formData.database_name}
                        </div>
                    )}
                </div>
            </div>

            <OutputConsole logs={logs} title="Connection Logs" />
        </div>
    );
};

export default DBConnectionPage;
