import React, { useState, useEffect } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar } from 'recharts';
import api from '../api';

const LSTMDashboard = () => {
  const [lstmData, setLstmData] = useState({
    predictions: [],
    patterns: {},
    isTraining: false,
    isPredicting: false
  });
  const [selectedPlant, setSelectedPlant] = useState('tomato');
  const [message, setMessage] = useState('');

  useEffect(() => {
    loadLSTMHistory();
    loadDiseasePatterns();
  }, []);

  const loadLSTMHistory = async () => {
    try {
      const response = await api.get('/api/lstm/history');
      if (response.data.success) {
        setLstmData(prev => ({
          ...prev,
          predictions: response.data.lstm_predictions
        }));
      }
    } catch (error) {
      console.error('Error loading LSTM history:', error);
    }
  };

  const loadDiseasePatterns = async () => {
    try {
      const response = await api.get('/api/lstm/patterns');
      if (response.data.success) {
        setLstmData(prev => ({
          ...prev,
          patterns: response.data.patterns
        }));
      }
    } catch (error) {
      console.error('Error loading disease patterns:', error);
    }
  };

  const trainLSTMModel = async () => {
    setLstmData(prev => ({ ...prev, isTraining: true }));
    setMessage('Training LSTM model...');
    
    try {
      const response = await api.post('/api/lstm/train');
      if (response.data.success) {
        setMessage(`✅ ${response.data.message} (${response.data.training_data_count} samples)`);
      } else {
        setMessage(`❌ ${response.data.message}`);
      }
    } catch (error) {
      setMessage(`❌ Training failed: ${error.response?.data?.error || error.message}`);
    } finally {
      setLstmData(prev => ({ ...prev, isTraining: false }));
    }
  };

  const makeLSTMPrediction = async () => {
    setLstmData(prev => ({ ...prev, isPredicting: true }));
    setMessage('Generating LSTM prediction...');
    
    try {
      const response = await api.post('/api/lstm/predict', {
        plant_type: selectedPlant
      });
      
      if (response.data.success) {
        const prediction = response.data.lstm_prediction;
        setMessage(`✅ LSTM Prediction: ${(prediction.predicted_confidence * 100).toFixed(1)}% confidence, ${prediction.trend} trend, ${prediction.risk_level} risk`);
        loadLSTMHistory(); // Refresh data
      } else {
        setMessage(`❌ ${response.data.message}`);
      }
    } catch (error) {
      setMessage(`❌ Prediction failed: ${error.response?.data?.error || error.message}`);
    } finally {
      setLstmData(prev => ({ ...prev, isPredicting: false }));
    }
  };

  const formatChartData = () => {
    return lstmData.predictions.slice(0, 20).reverse().map((pred, index) => ({
      index: index + 1,
      confidence: (pred.predicted_confidence * 100).toFixed(1),
      risk: pred.risk_level === 'high' ? 3 : pred.risk_level === 'medium' ? 2 : 1,
      trend: pred.trend === 'increasing' ? 1 : -1,
      date: new Date(pred.created_at).toLocaleDateString()
    }));
  };

  const formatPatternsData = () => {
    return Object.entries(lstmData.patterns).map(([disease, data]) => ({
      disease: disease.replace('_', ' ').toUpperCase(),
      frequency: data.frequency,
      confidence: (data.avg_confidence * 100).toFixed(1)
    }));
  };

  return (
    <div className="max-w-7xl mx-auto p-6">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">LSTM Disease Prediction</h1>
        <p className="text-gray-600">Long Short-Term Memory neural network for temporal disease pattern analysis</p>
      </div>

      {/* Control Panel */}
      <div className="bg-white rounded-lg shadow-md p-6 mb-6">
        <h2 className="text-xl font-semibold mb-4">LSTM Controls</h2>
        
        <div className="flex flex-wrap gap-4 items-center mb-4">
          <button
            onClick={trainLSTMModel}
            disabled={lstmData.isTraining}
            className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 disabled:opacity-50"
          >
            {lstmData.isTraining ? 'Training...' : 'Train LSTM Model'}
          </button>
          
          <select
            value={selectedPlant}
            onChange={(e) => setSelectedPlant(e.target.value)}
            className="border border-gray-300 rounded-lg px-3 py-2"
          >
            <option value="tomato">Tomato</option>
            <option value="potato">Potato</option>
          </select>
          
          <button
            onClick={makeLSTMPrediction}
            disabled={lstmData.isPredicting}
            className="bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700 disabled:opacity-50"
          >
            {lstmData.isPredicting ? 'Predicting...' : `Predict ${selectedPlant} Trend`}
          </button>
        </div>
        
        {message && (
          <div className="bg-gray-100 border-l-4 border-blue-500 p-4 rounded">
            <p className="text-sm">{message}</p>
          </div>
        )}
      </div>

      {/* LSTM Predictions Chart */}
      <div className="bg-white rounded-lg shadow-md p-6 mb-6">
        <h2 className="text-xl font-semibold mb-4">LSTM Prediction Trends</h2>
        {lstmData.predictions.length > 0 ? (
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={formatChartData()}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="index" />
              <YAxis />
              <Tooltip 
                formatter={(value, name) => [
                  name === 'confidence' ? `${value}%` : value,
                  name === 'confidence' ? 'Predicted Confidence' : 'Risk Level'
                ]}
              />
              <Legend />
              <Line 
                type="monotone" 
                dataKey="confidence" 
                stroke="#8884d8" 
                strokeWidth={2}
                name="Predicted Confidence (%)"
              />
              <Line 
                type="monotone" 
                dataKey="risk" 
                stroke="#82ca9d" 
                strokeWidth={2}
                name="Risk Level (1-3)"
              />
            </LineChart>
          </ResponsiveContainer>
        ) : (
          <div className="text-center py-8 text-gray-500">
            No LSTM predictions available. Train the model and make predictions first.
          </div>
        )}
      </div>

      {/* Disease Patterns */}
      <div className="bg-white rounded-lg shadow-md p-6 mb-6">
        <h2 className="text-xl font-semibold mb-4">Disease Pattern Analysis</h2>
        {Object.keys(lstmData.patterns).length > 0 ? (
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={formatPatternsData()}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="disease" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="frequency" fill="#8884d8" name="Frequency" />
              <Bar dataKey="confidence" fill="#82ca9d" name="Avg Confidence %" />
            </BarChart>
          </ResponsiveContainer>
        ) : (
          <div className="text-center py-8 text-gray-500">
            No pattern data available. Need more prediction history.
          </div>
        )}
      </div>

      {/* Recent LSTM Predictions Table */}
      <div className="bg-white rounded-lg shadow-md p-6">
        <h2 className="text-xl font-semibold mb-4">Recent LSTM Predictions</h2>
        {lstmData.predictions.length > 0 ? (
          <div className="overflow-x-auto">
            <table className="min-w-full table-auto">
              <thead>
                <tr className="bg-gray-50">
                  <th className="px-4 py-2 text-left">Plant Type</th>
                  <th className="px-4 py-2 text-left">Predicted Confidence</th>
                  <th className="px-4 py-2 text-left">Trend</th>
                  <th className="px-4 py-2 text-left">Risk Level</th>
                  <th className="px-4 py-2 text-left">Date</th>
                </tr>
              </thead>
              <tbody>
                {lstmData.predictions.slice(0, 10).map((pred) => (
                  <tr key={pred.id} className="border-b">
                    <td className="px-4 py-2 capitalize">{pred.plant_type}</td>
                    <td className="px-4 py-2">{(pred.predicted_confidence * 100).toFixed(1)}%</td>
                    <td className="px-4 py-2">
                      <span className={`px-2 py-1 rounded text-sm ${
                        pred.trend === 'increasing' 
                          ? 'bg-red-100 text-red-800' 
                          : 'bg-green-100 text-green-800'
                      }`}>
                        {pred.trend}
                      </span>
                    </td>
                    <td className="px-4 py-2">
                      <span className={`px-2 py-1 rounded text-sm ${
                        pred.risk_level === 'high' 
                          ? 'bg-red-100 text-red-800' 
                          : pred.risk_level === 'medium'
                          ? 'bg-yellow-100 text-yellow-800'
                          : 'bg-green-100 text-green-800'
                      }`}>
                        {pred.risk_level}
                      </span>
                    </td>
                    <td className="px-4 py-2">{new Date(pred.created_at).toLocaleDateString()}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <div className="text-center py-8 text-gray-500">
            No LSTM predictions yet. Train the model and make predictions.
          </div>
        )}
      </div>

      {/* LSTM Info */}
      <div className="bg-blue-50 border border-blue-200 rounded-lg p-6 mt-6">
        <h3 className="text-lg font-semibold text-blue-900 mb-2">About LSTM Disease Prediction</h3>
        <p className="text-blue-800 text-sm">
          The LSTM (Long Short-Term Memory) neural network analyzes temporal patterns in disease predictions 
          to forecast future disease trends. It considers factors like confidence levels, severity patterns, 
          and disease progression over time to provide predictive insights for better crop management.
        </p>
      </div>
    </div>
  );
};

export default LSTMDashboard;