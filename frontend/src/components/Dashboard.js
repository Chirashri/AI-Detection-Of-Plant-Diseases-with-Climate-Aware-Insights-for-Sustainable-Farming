import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, PieChart, Pie, Cell, ResponsiveContainer, LineChart, Line } from 'recharts';
import { TrendingUp, Database, Activity, AlertTriangle, RefreshCw } from 'lucide-react';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
    // Auto-refresh every 30 seconds
    const interval = setInterval(fetchStats, 30000);
    return () => clearInterval(interval);
  }, []);

  const fetchStats = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/stats');
      setStats(response.data);
    } catch (error) {
      console.error('Failed to fetch stats:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  if (!stats) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500">Failed to load dashboard data</p>
      </div>
    );
  }

  const diseaseData = Object.entries(stats.disease_distribution).map(([disease, count]) => ({
    name: disease.replace('_', ' '),
    value: count
  }));

  const plantData = Object.entries(stats.plant_distribution).map(([plant, count]) => ({
    name: plant,
    count: count
  }));

  const COLORS = ['#22c55e', '#ef4444', '#f59e0b', '#3b82f6', '#8b5cf6'];

  return (
    <div className="max-w-6xl mx-auto">
      <h1 className="text-3xl font-bold mb-8">Analytics Dashboard</h1>

      {/* Stats Cards */}
      <div className="grid md:grid-cols-4 gap-6 mb-8">
        <div className="bg-white rounded-lg shadow-md p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium text-gray-600">Total Predictions</p>
              <p className="text-2xl font-bold text-gray-900">{stats.total_predictions}</p>
            </div>
            <div className="bg-blue-100 p-3 rounded-full">
              <Activity className="text-blue-600" size={24} />
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-md p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium text-gray-600">Dataset Entries</p>
              <p className="text-2xl font-bold text-gray-900">{stats.total_dataset}</p>
            </div>
            <div className="bg-green-100 p-3 rounded-full">
              <Database className="text-green-600" size={24} />
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-md p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium text-gray-600">Disease Types</p>
              <p className="text-2xl font-bold text-gray-900">{Object.keys(stats.disease_distribution).length}</p>
            </div>
            <div className="bg-yellow-100 p-3 rounded-full">
              <AlertTriangle className="text-yellow-600" size={24} />
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-md p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium text-gray-600">Plant Types</p>
              <p className="text-2xl font-bold text-gray-900">{Object.keys(stats.plant_distribution).length}</p>
            </div>
            <div className="bg-purple-100 p-3 rounded-full">
              <TrendingUp className="text-purple-600" size={24} />
            </div>
          </div>
        </div>
      </div>

      {/* Refresh Button */}
      <div className="mb-6 flex justify-end">
        <button
          onClick={fetchStats}
          className="flex items-center px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
        >
          <RefreshCw size={16} className="mr-2" />
          Refresh Data
        </button>
      </div>

      {/* Charts */}
      <div className="grid lg:grid-cols-2 gap-8">
        {/* Disease Distribution */}
        <div className="bg-white rounded-lg shadow-md p-6">
          <h2 className="text-xl font-semibold mb-4">Disease Distribution</h2>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={diseaseData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {diseaseData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Plant Type Analysis */}
        <div className="bg-white rounded-lg shadow-md p-6">
          <h2 className="text-xl font-semibold mb-4">Plant Type Analysis</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={plantData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="count" fill="#22c55e" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Prediction Timeline */}
      {stats.prediction_timeline && stats.prediction_timeline.length > 0 && (
        <div className="mt-8 bg-white rounded-lg shadow-md p-6">
          <h2 className="text-xl font-semibold mb-4">Prediction Confidence Trends</h2>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={stats.prediction_timeline}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis domain={[0, 1]} />
              <Tooltip formatter={(value) => [`${(value * 100).toFixed(1)}%`, 'Confidence']} />
              <Line type="monotone" dataKey="confidence" stroke="#3b82f6" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      )}

      {/* Severity Distribution */}
      {stats.severity_distribution && (
        <div className="mt-8 bg-white rounded-lg shadow-md p-6">
          <h2 className="text-xl font-semibold mb-4">Severity Distribution</h2>
          <div className="grid md:grid-cols-3 gap-4">
            {Object.entries(stats.severity_distribution).map(([severity, count]) => (
              <div key={severity} className={`p-4 rounded-lg ${
                severity === 'high' ? 'bg-red-100 text-red-800' :
                severity === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                'bg-green-100 text-green-800'
              }`}>
                <div className="text-2xl font-bold">{count}</div>
                <div className="text-sm capitalize">{severity} Severity</div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recent Predictions */}
      {stats.recent_predictions && stats.recent_predictions.length > 0 && (
        <div className="mt-8 bg-white rounded-lg shadow-md p-6">
          <h2 className="text-xl font-semibold mb-4">Recent Predictions</h2>
          <div className="overflow-x-auto">
            <table className="min-w-full table-auto">
              <thead>
                <tr className="bg-gray-50">
                  <th className="px-4 py-2 text-left">Plant Type</th>
                  <th className="px-4 py-2 text-left">Disease</th>
                  <th className="px-4 py-2 text-left">Confidence</th>
                  <th className="px-4 py-2 text-left">Severity</th>
                  <th className="px-4 py-2 text-left">Date</th>
                </tr>
              </thead>
              <tbody>
                {stats.recent_predictions.map((pred) => (
                  <tr key={pred.id} className="border-b">
                    <td className="px-4 py-2 capitalize">{pred.plant_type}</td>
                    <td className="px-4 py-2 capitalize">{pred.disease.replace('_', ' ')}</td>
                    <td className="px-4 py-2">{(pred.confidence * 100).toFixed(1)}%</td>
                    <td className="px-4 py-2">
                      <span className={`px-2 py-1 rounded text-sm ${
                        pred.severity === 'high' ? 'bg-red-100 text-red-800' :
                        pred.severity === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                        'bg-green-100 text-green-800'
                      }`}>
                        {pred.severity}
                      </span>
                    </td>
                    <td className="px-4 py-2">{new Date(pred.created_at).toLocaleDateString()}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* System Overview */}
      <div className="mt-8 bg-white rounded-lg shadow-md p-6">
        <h2 className="text-xl font-semibold mb-4">System Overview</h2>
        <div className="grid md:grid-cols-2 gap-6">
          <div>
            <h3 className="font-medium mb-2">Most Common Diseases</h3>
            <div className="space-y-2">
              {Object.entries(stats.disease_distribution)
                .sort(([,a], [,b]) => b - a)
                .slice(0, 5)
                .map(([disease, count]) => (
                  <div key={disease} className="flex justify-between items-center p-2 bg-gray-50 rounded">
                    <span className="capitalize">{disease.replace('_', ' ')}</span>
                    <span className="font-medium">{count}</span>
                  </div>
                ))}
            </div>
          </div>
          
          <div>
            <h3 className="font-medium mb-2">Plant Analysis</h3>
            <div className="space-y-2">
              {Object.entries(stats.plant_distribution).map(([plant, count]) => (
                <div key={plant} className="flex justify-between items-center p-2 bg-gray-50 rounded">
                  <span className="capitalize">{plant}</span>
                  <span className="font-medium">{count} predictions</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;