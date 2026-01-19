import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const uploadText = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await axios.post(`${API_URL}/api/texts/upload`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  
  return response.data;
};

export const getAllTexts = async () => {
  const response = await api.get('/api/texts/');
  return response.data;
};

export const getTextById = async (id) => {
  const response = await api.get(`/api/texts/${id}`);
  return response.data;
};

export const deleteText = async (id) => {
  const response = await api.delete(`/api/texts/${id}`);
  return response.data;
};

export const getAnalysis = async (documentId) => {
  const response = await api.get(`/api/analysis/${documentId}`);
  return response.data;
};

export const getAllAnalyses = async () => {
  const response = await api.get('/api/analysis/');
  return response.data;
};

export const searchTexts = async (query, sentiment = null) => {
  const params = { query };
  if (sentiment) params.sentiment = sentiment;
  
  const response = await api.get('/api/search/', { params });
  return response.data;
};

export default api;
