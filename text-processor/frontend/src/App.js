import React, { useState } from 'react';
import './App.css';
import TextUploader from './components/TextUploader';
import AnalysisResults from './components/AnalysisResults';
import SearchInterface from './components/SearchInterface';
import Dashboard from './components/Dashboard';

function App() {
  const [activeTab, setActiveTab] = useState('upload');
  const [latestAnalysis, setLatestAnalysis] = useState(null);
  const [refreshTrigger, setRefreshTrigger] = useState(0);

  const handleUploadSuccess = (result) => {
    setLatestAnalysis({
      analysis: result.analysis,
      filename: result.filename
    });
    setRefreshTrigger(prev => prev + 1);
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>🔍 Text Processor</h1>
        <p>Parallel Text Analysis System</p>
      </header>

      <nav className="nav-tabs">
        <button 
          className={activeTab === 'upload' ? 'active' : ''} 
          onClick={() => setActiveTab('upload')}
        >
          Upload
        </button>
        <button 
          className={activeTab === 'search' ? 'active' : ''} 
          onClick={() => setActiveTab('search')}
        >
          Search
        </button>
        <button 
          className={activeTab === 'dashboard' ? 'active' : ''} 
          onClick={() => setActiveTab('dashboard')}
        >
          Dashboard
        </button>
      </nav>

      <main className="app-content">
        {activeTab === 'upload' && (
          <>
            <TextUploader onUploadSuccess={handleUploadSuccess} />
            {latestAnalysis && (
              <AnalysisResults 
                analysis={latestAnalysis.analysis}
                filename={latestAnalysis.filename}
              />
            )}
          </>
        )}
        
        {activeTab === 'search' && <SearchInterface />}
        
        {activeTab === 'dashboard' && <Dashboard refreshTrigger={refreshTrigger} />}
      </main>
    </div>
  );
}

export default App;
