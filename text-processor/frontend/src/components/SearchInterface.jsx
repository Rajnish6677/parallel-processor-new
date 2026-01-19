import React, { useState } from 'react';
import { searchTexts } from '../services/api';

const SearchInterface = () => {
  const [query, setQuery] = useState('');
  const [sentiment, setSentiment] = useState('');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleSearch = async () => {
    if (!query.trim()) return;

    setLoading(true);
    try {
      const data = await searchTexts(query, sentiment || null);
      setResults(data);
    } catch (err) {
      console.error('Search failed:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="search-container">
      <h2>Search Documents</h2>
      
      <div className="search-controls">
        <input
          type="text"
          placeholder="Search text..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
        />
        
        <select value={sentiment} onChange={(e) => setSentiment(e.target.value)}>
          <option value="">All Sentiments</option>
          <option value="positive">Positive</option>
          <option value="neutral">Neutral</option>
          <option value="negative">Negative</option>
        </select>
        
        <button onClick={handleSearch} disabled={loading}>
          {loading ? 'Searching...' : 'Search'}
        </button>
      </div>

      <div className="search-results">
        {results.length === 0 && !loading && query && (
          <p>No results found</p>
        )}
        
        {results.map((doc) => (
          <div key={doc._id} className="result-card">
            <h4>{doc.filename}</h4>
            <p className="result-preview">
              {doc.content.substring(0, 200)}...
            </p>
            {doc.analysis && (
              <div className="result-meta">
                <span className="sentiment-badge" data-sentiment={doc.analysis.sentiment_label}>
                  {doc.analysis.sentiment_label}
                </span>
                <span>Words: {doc.word_count}</span>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
};

export default SearchInterface;
