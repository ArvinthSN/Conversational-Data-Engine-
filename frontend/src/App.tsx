import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Sidebar from './components/Sidebar';
import HomePage from './pages/HomePage';
import DBConnectionPage from './pages/DBConnectionPage';
import SchemaDesignerPage from './pages/SchemaDesignerPage';
import ImportanceRetrieverPage from './pages/ImportanceRetrieverPage';
import DatasetCollectorPage from './pages/DatasetCollectorPage';
import VoiceAssistantPage from './pages/VoiceAssistantPage';
import './styles/App.css';

const App: React.FC = () => {
    return (
        <Router>
            <div className="app">
                <Sidebar />
                <main className="mainContent">
                    <Routes>
                        <Route path="/" element={<HomePage />} />
                        <Route path="/db-connection" element={<DBConnectionPage />} />
                        <Route path="/schema" element={<SchemaDesignerPage />} />
                        <Route path="/retriever" element={<ImportanceRetrieverPage />} />
                        <Route path="/datasets" element={<DatasetCollectorPage />} />
                        <Route path="/voice" element={<VoiceAssistantPage />} />
                    </Routes>
                </main>
            </div>
        </Router>
    );
};

export default App;
