import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add response interceptor for better error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.code === 'ECONNABORTED') {
      console.error('Request timeout');
    } else if (error.response) {
      console.error('Response error:', error.response.status, error.response.data);
    } else if (error.request) {
      console.error('Network error - Backend may not be running');
    }
    return Promise.reject(error);
  }
);

export const healthCheck = () => api.get('/api/health');
export const predictDisease = (data) => api.post('/api/predict', data);
export const getPredictions = () => api.get('/api/predictions');
export const addDataset = (data) => api.post('/api/dataset', data);
export const getDataset = () => api.get('/api/dataset');
export const getStats = () => api.get('/api/stats');

export default api;