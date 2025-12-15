import React from 'react';
import styles from '../styles/TableRenderer.module.css';

interface TableRendererProps {
    columns: string[];
    rows: Record<string, any>[];
    maxRows?: number;
}

const TableRenderer: React.FC<TableRendererProps> = ({ columns, rows, maxRows = 100 }) => {
    const displayRows = rows.slice(0, maxRows);

    if (columns.length === 0 || rows.length === 0) {
        return (
            <div className={styles.emptyState}>
                No data to display
            </div>
        );
    }

    return (
        <div className={styles.tableContainer}>
            <div className={styles.tableInfo}>
                Showing {displayRows.length} of {rows.length} rows
            </div>
            <div className={styles.tableWrapper}>
                <table className={styles.table}>
                    <thead>
                        <tr>
                            {columns.map((column, index) => (
                                <th key={index}>{column}</th>
                            ))}
                        </tr>
                    </thead>
                    <tbody>
                        {displayRows.map((row, rowIndex) => (
                            <tr key={rowIndex}>
                                {columns.map((column, colIndex) => (
                                    <td key={colIndex}>
                                        {row[column] !== null && row[column] !== undefined
                                            ? String(row[column])
                                            : <span className={styles.null}>NULL</span>}
                                    </td>
                                ))}
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default TableRenderer;
