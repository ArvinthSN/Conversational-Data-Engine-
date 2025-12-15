import React, { useState, useRef } from 'react';
import styles from '../styles/FileUploader.module.css';

interface FileUploaderProps {
    onFileSelect: (file: File) => void;
    acceptedTypes?: string;
    label?: string;
}

const FileUploader: React.FC<FileUploaderProps> = ({
    onFileSelect,
    acceptedTypes = '.pdf,.txt',
    label = 'Upload File'
}) => {
    const [isDragging, setIsDragging] = useState(false);
    const fileInputRef = useRef<HTMLInputElement>(null);

    const handleDragOver = (e: React.DragEvent) => {
        e.preventDefault();
        setIsDragging(true);
    };

    const handleDragLeave = () => {
        setIsDragging(false);
    };

    const handleDrop = (e: React.DragEvent) => {
        e.preventDefault();
        setIsDragging(false);

        const files = e.dataTransfer.files;
        if (files.length > 0) {
            onFileSelect(files[0]);
        }
    };

    const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const files = e.target.files;
        if (files && files.length > 0) {
            onFileSelect(files[0]);
        }
    };

    const handleClick = () => {
        fileInputRef.current?.click();
    };

    return (
        <div
            className={`${styles.uploader} ${isDragging ? styles.dragging : ''}`}
            onDragOver={handleDragOver}
            onDragLeave={handleDragLeave}
            onDrop={handleDrop}
            onClick={handleClick}
        >
            <input
                ref={fileInputRef}
                type="file"
                accept={acceptedTypes}
                onChange={handleFileChange}
                style={{ display: 'none' }}
            />
            <div className={styles.uploadIcon}>📁</div>
            <p className={styles.uploadText}>{label}</p>
            <p className={styles.uploadHint}>Click or drag and drop</p>
        </div>
    );
};

export default FileUploader;
