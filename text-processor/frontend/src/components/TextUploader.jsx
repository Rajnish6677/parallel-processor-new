import React, { useState } from 'react';
import { uploadText } from '../services/api';

const TextUploader = ({ onUploadSuccess }) => {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setError('');
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const result = await uploadText(file);
      onUploadSuccess(result);
      setFile(null);
      document.getElementById('fileInput').value = '';
    } catch (err) {
      setError('Failed to upload file: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="uploader-container">
      <h2>Upload Text Document</h2>
      <div className="upload-section">
        <input
          id="fileInput"
          type="file"
          accept=".txt,.csv"
          onChange={handleFileChange}
          disabled={loading}
        />
        <button onClick={handleUpload} disabled={loading || !file}>
          {loading ? 'Uploading...' : 'Upload & Analyze'}
        </button>
      </div>
      {error && <div className="error-message">{error}</div>}
      {file && <div className="file-info">Selected: {file.name}</div>}
    </div>
  );
};

export default TextUploader;
