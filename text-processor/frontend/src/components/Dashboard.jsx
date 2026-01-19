import React, { useState, useEffect } from 'react';
import { getAllTexts, deleteText } from '../services/api';

const Dashboard = ({ refreshTrigger }) => {
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDocuments();
  }, [refreshTrigger]);

  const loadDocuments = async () => {
    setLoading(true);
    try {
      const data = await getAllTexts();
      setDocuments(data);
    } catch (err) {
      console.error('Failed to load documents:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this document?')) return;
    
    try {
      await deleteText(id);
      loadDocuments();
    } catch (err) {
      console.error('Failed to delete document:', err);
    }
  };

  if (loading) return <div>Loading documents...</div>;

  return (
    <div className="dashboard">
      <h2>Document Library</h2>
      
      <div className="documents-list">
        {documents.length === 0 ? (
          <p>No documents uploaded yet</p>
        ) : (
          documents.map((doc) => (
            <div key={doc._id} className="document-card">
              <div className="document-header">
                <h4>{doc.filename}</h4>
                <button 
                  className="delete-btn" 
                  onClick={() => handleDelete(doc._id)}
                >
                  Delete
                </button>
              </div>
              <div className="document-info">
                <span>Words: {doc.word_count}</span>
                <span>Uploaded: {new Date(doc.uploaded_at).toLocaleDateString()}</span>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default Dashboard;
