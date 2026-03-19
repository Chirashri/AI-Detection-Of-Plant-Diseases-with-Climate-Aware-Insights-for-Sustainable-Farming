import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Calendar, Eye, Filter } from 'lucide-react';

const History = () => {
  const [predictions, setPredictions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchPredictions();
  }, []);

  const fetchPredictions = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/predictions');
      setPredictions(response.data);
    } catch (error) {
      console.error('Failed to fetch predictions:', error);
    } finally {
      setLoading(false);
    }
  };

  const filteredPredictions = predictions.filter(prediction => {
    if (filter === 'all') return true;
    return prediction.plant_type === filter;
  });

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'high': return 'bg-red-100 text-red-800';
      case 'medium': return 'bg-yellow-100 text-yellow-800';
      case 'low': return 'bg-green-100 text-green-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Prediction History</h1>
        
        {/* Filter */}
        <div className="flex items-center space-x-2">
          <Filter size={20} />
          <select
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            className="p-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500"
          >
            <option value="all">All Plants</option>
            <option value="potato">Potato</option>
            <option value="tomato">Tomato</option>
          </select>
        </div>
      </div>

      {filteredPredictions.length === 0 ? (
        <div className="text-center py-12">
          <Eye size={48} className="mx-auto mb-4 text-gray-400" />
          <p className="text-gray-500">No predictions found</p>
        </div>
      ) : (
        <div className="grid gap-4">
          {filteredPredictions.map((prediction) => (
            <div key={prediction.id} className="bg-white rounded-lg shadow-md p-6">
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <div className="flex items-center space-x-4 mb-2">
                    <h3 className="text-lg font-semibold capitalize">
                      {prediction.plant_type} - {prediction.disease.replace('_', ' ')}
                    </h3>
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${getSeverityColor(prediction.severity)}`}>
                      {prediction.severity.toUpperCase()}
                    </span>
                  </div>
                  
                  <div className="grid md:grid-cols-3 gap-4 text-sm text-gray-600">
                    <div>
                      <span className="font-medium">Confidence:</span> {(prediction.confidence * 100).toFixed(1)}%
                    </div>
                    <div className="flex items-center">
                      <Calendar size={16} className="mr-1" />
                      {new Date(prediction.created_at).toLocaleDateString()}
                    </div>
                    <div>
                      <span className="font-medium">ID:</span> #{prediction.id}
                    </div>
                  </div>
                </div>
                
                {prediction.image_path && (
                  <div className="ml-4">
                    <img
                      src={`http://localhost:5000/${prediction.image_path}`}
                      alt="Plant"
                      className="w-16 h-16 object-cover rounded-lg"
                    />
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default History;