import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import styles from '../styles/Sidebar.module.css';

const Sidebar: React.FC = () => {
    const location = useLocation();

    const menuItems = [
        { path: '/', icon: '🏠', label: 'Data Engine' },
        { path: '/db-connection', icon: '🔌', label: 'DB Connection' },
        { path: '/schema', icon: '📊', label: 'Schema Designer' },
        { path: '/retriever', icon: '🔍', label: 'Importance Retriever' },
        { path: '/datasets', icon: '📚', label: 'Dataset Collector' },
    ];

    return (
        <div className={styles.sidebar}>
            <div className={styles.logo}>
                <div className={styles.logoIcon}>⚡</div>
            </div>

            <nav className={styles.nav}>
                {menuItems.map((item) => (
                    <Link
                        key={item.path}
                        to={item.path}
                        className={`${styles.navItem} ${location.pathname === item.path ? styles.active : ''}`}
                        title={item.label}
                    >
                        <span className={styles.icon}>{item.icon}</span>
                    </Link>
                ))}
            </nav>

            <div className={styles.bottomNav}>
                <Link
                    to="/voice"
                    className={`${styles.navItem} ${location.pathname === '/voice' ? styles.active : ''}`}
                    title="Voice Assistant"
                >
                    <span className={styles.icon}>🎤</span>
                </Link>
            </div>
        </div>
    );
};

export default Sidebar;
