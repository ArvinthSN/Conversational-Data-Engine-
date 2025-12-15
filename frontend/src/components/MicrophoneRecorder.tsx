
import React, { useState, useRef, useEffect } from 'react';
import styles from '../styles/MicrophoneRecorder.module.css';

interface MicrophoneRecorderProps {
    onTranscript: (text: string) => void;
    isRecording: boolean;
    onRecordingChange: (isRecording: boolean) => void;
    onError?: (error: string) => void;
}

const MicrophoneRecorder: React.FC<MicrophoneRecorderProps> = ({
    onTranscript,
    isRecording,
    onRecordingChange,
    onError
}) => {
    const [transcript, setTranscript] = useState('');
    const recognitionRef = useRef<any>(null);

    useEffect(() => {
        // Check if browser supports Web Speech API
        const SpeechRecognition = (window as any).SpeechRecognition || (window as any).webkitSpeechRecognition;

        if (SpeechRecognition) {
            const recognition = new SpeechRecognition();
            recognition.continuous = true;
            recognition.interimResults = true;
            recognition.lang = 'en-US';

            recognition.onstart = () => {
                console.log('Voice recognition started');
            };

            recognition.onresult = (event: any) => {
                let finalTranscript = '';
                for (let i = event.resultIndex; i < event.results.length; i++) {
                    const transcriptPart = event.results[i][0].transcript;
                    if (event.results[i].isFinal) {
                        finalTranscript += transcriptPart + ' ';
                    }
                }

                if (finalTranscript) {
                    const text = finalTranscript.trim();
                    setTranscript(prev => prev + text);
                    onTranscript(text);
                }
            };

            recognition.onerror = (event: any) => {
                console.error('Speech recognition error:', event.error);
                let errorMessage = 'An error occurred with voice recognition.';

                if (event.error === 'not-allowed') {
                    errorMessage = 'Microphone access denied. Please allow microphone permissions.';
                } else if (event.error === 'no-speech') {
                    return; // Ignore no-speech errors to prevent spam
                } else if (event.error === 'network') {
                    errorMessage = 'Network error. Please check your connection.';
                }

                if (onError) onError(errorMessage);
                onRecordingChange(false);
            };

            recognition.onend = () => {
                // Auto-restart if still supposed to be recording
                if (isRecording) {
                    try {
                        recognition.start();
                    } catch (e) {
                        onRecordingChange(false);
                    }
                }
            };

            recognitionRef.current = recognition;
        } else {
            if (onError) onError('Your browser does not support voice recognition. Please use Chrome or Edge.');
        }

        return () => {
            if (recognitionRef.current) {
                recognitionRef.current.stop();
            }
        };
    }, [onTranscript, onRecordingChange, onError]);

    useEffect(() => {
        if (!recognitionRef.current) return;

        try {
            if (isRecording) {
                setTranscript('');
                recognitionRef.current.start();
            } else {
                recognitionRef.current.stop();
            }
        } catch (error) {
            // Ignore errors when starting/stopping (e.g. already started)
        }
    }, [isRecording]);

    const toggleRecording = () => {
        onRecordingChange(!isRecording);
    };

    return (
        <div className={styles.recorder}>
            <button
                className={`${styles.micButton} ${isRecording ? styles.recording : ''}`}
                onClick={toggleRecording}
                aria-label={isRecording ? "Stop recording" : "Start recording"}
            >
                <div className={styles.waves}>
                    <div className={styles.wave}></div>
                    <div className={styles.wave}></div>
                    <div className={styles.wave}></div>
                </div>
                <span className={styles.micIcon}>
                    {isRecording ? '⏹' : '🎤'}
                </span>
            </button>

            <div className={styles.statusLabel}>
                {isRecording ? 'Listening...' : 'Click to Speak'}
            </div>
        </div>
    );
};

export default MicrophoneRecorder;
