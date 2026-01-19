import React from 'react';

const AnalysisResults = ({ analysis, filename }) => {
  if (!analysis) return null;

  const getSentimentColor = (label) => {
    switch (label) {
      case 'positive': return '#4caf50';
      case 'negative': return '#f44336';
      default: return '#ff9800';
    }
  };

  const getLanguageFlag = (code) => {
    const flags = {
      'en': '🇬🇧',
      'es': '🇪🇸',
      'fr': '🇫🇷',
      'de': '🇩🇪',
      'hi': '🇮🇳',
      'zh-cn': '🇨🇳',
      'ja': '🇯🇵',
      'ar': '🇸🇦',
      'ru': '🇷🇺',
      'pt': '🇵🇹',
      'it': '🇮🇹',
      'ko': '🇰🇷',
    };
    return flags[code] || '🌍';
  };

  return (
    <div className="analysis-results">
      <h3>Analysis Results: {filename}</h3>
      
      <div className="stats-grid">
        <div className="stat-card">
          <h4>Word Count</h4>
          <p className="stat-value">{analysis.word_count}</p>
        </div>
        
        {/* Language Detection Card */}
        {analysis.language && (
          <div className="stat-card language-card">
            <h4>Language</h4>
            <p className="stat-value">
              {getLanguageFlag(analysis.language.language_code)} {analysis.language.language_name}
            </p>
            <p className="stat-detail">
              Confidence: {(analysis.language.confidence * 100).toFixed(1)}%
            </p>
            {analysis.language.is_multilingual && (
              <span className="multilingual-badge">Multilingual</span>
            )}
          </div>
        )}
        
        <div className="stat-card">
          <h4>Sentiment</h4>
          <p 
            className="stat-value" 
            style={{ color: getSentimentColor(analysis.sentiment_label) }}
          >
            {analysis.sentiment_label}
          </p>
          <p className="stat-detail">Score: {analysis.sentiment_score}</p>
        </div>
        
        <div className="stat-card">
          <h4>Patterns Found</h4>
          <p className="stat-value">{analysis.patterns_found?.length || 0}</p>
        </div>
        
        <div className="stat-card">
          <h4>Chunks Processed</h4>
          <p className="stat-value">{analysis.chunks_processed}</p>
        </div>
      </div>

      {/* Show all detected languages if multilingual */}
      {analysis.language && analysis.language.all_detected_languages && 
       analysis.language.all_detected_languages.length > 1 && (
        <div className="detected-languages">
          <h4>All Detected Languages</h4>
          <div className="language-list">
            {analysis.language.all_detected_languages.map((lang, index) => (
              <div key={index} className="language-item">
                <span className="language-flag">{getLanguageFlag(lang.code)}</span>
                <span className="language-name">{lang.name}</span>
                <span className="language-prob">{(lang.probability * 100).toFixed(1)}%</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {analysis.keywords && analysis.keywords.length > 0 && (
        <div className="keywords-section">
          <h4>Top Keywords</h4>
          <div className="keywords-list">
            {analysis.keywords.map((keyword, index) => (
              <span key={index} className="keyword-tag">{keyword}</span>
            ))}
          </div>
        </div>
      )}

      {analysis.patterns_found && analysis.patterns_found.length > 0 && (
        <div className="patterns-section">
          <h4>Detected Patterns</h4>
          <div className="patterns-list">
            {analysis.patterns_found.slice(0, 10).map((pattern, index) => (
              <div key={index} className="pattern-item">
                <span className="pattern-type">{pattern.type}</span>
                <span className="pattern-value">{pattern.value}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default AnalysisResults;
