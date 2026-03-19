import React, { useState, useEffect, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import axios from 'axios';
import { Upload, Plus, Database, Trash2 } from 'lucide-react';

const Dataset = () => {
  const [dataset, setDataset] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showAddForm, setShowAddForm] = useState(false);
  const [formData, setFormData] = useState({
    name: '',
    plant_type: 'potato',
    disease_class: 'healthy',
    is_training: true
  });
  const [selectedFile, setSelectedFile] = useState(null);

  useEffect(() => {
    fetchDataset();
  }, []);

  const fetchDataset = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/dataset');
      setDataset(response.data);
    } catch (error) {
      console.error('Failed to fetch dataset:', error);
    } finally {
      setLoading(false);
    }
  };

  const onDrop = useCallback((acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setSelectedFile(file);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpeg', '.jpg', '.png']
    },
    multiple: false
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!selectedFile) {
      alert('Please select an image');
      return;
    }

    try {
      const reader = new FileReader();
      reader.onload = async (e) => {
        const base64Image = e.target.result;
        
        const response = await axios.post('http://localhost:5000/api/dataset', {
          ...formData,
          image: base64Image
        });

        if (response.data.success) {
          setShowAddForm(false);
          setFormData({
            name: '',
            plant_type: 'potato',
            disease_class: 'healthy',
            is_training: true
          });
          setSelectedFile(null);
          fetchDataset();
        }
      };
      reader.readAsDataURL(selectedFile);
    } catch (error) {
      console.error('Failed to add dataset entry:', error);
    }
  };

  const diseaseOptions = {
    potato: ['healthy', 'early_blight', 'late_blight'],
    tomato: ['healthy', 'early_blight', 'late_blight', 'bacterial_spot']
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
        <h1 className="text-3xl font-bold">Dataset Management</h1>
        <button
          onClick={() => setShowAddForm(true)}
          className="bg-primary-600 text-white px-4 py-2 rounded-md hover:bg-primary-700 flex items-center space-x-2"
        >
          <Plus size={20} />
          <span>Add Entry</span>
        </button>
      </div>

      {/* Add Form Modal */}
      {showAddForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-md">
            <h2 className="text-xl font-semibold mb-4">Add Dataset Entry</h2>
            
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Name</label>
                <input
                  type="text"
                  value={formData.name}
                  onChange={(e) => setFormData({...formData, name: e.target.value})}
                  className="w-full p-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium mb-1">Plant Type</label>
                <select
                  value={formData.plant_type}
                  onChange={(e) => setFormData({...formData, plant_type: e.target.value, disease_class: 'healthy'})}
                  className="w-full p-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500"
                >
                  <option value="potato">Potato</option>
                  <option value="tomato">Tomato</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium mb-1">Disease Class</label>
                <select
                  value={formData.disease_class}
                  onChange={(e) => setFormData({...formData, disease_class: e.target.value})}
                  className="w-full p-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500"
                >
                  {diseaseOptions[formData.plant_type].map(disease => (
                    <option key={disease} value={disease}>{disease.replace('_', ' ')}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="flex items-center">
                  <input
                    type="checkbox"
                    checked={formData.is_training}
                    onChange={(e) => setFormData({...formData, is_training: e.target.checked})}
                    className="mr-2"
                  />
                  Training Data
                </label>
              </div>

              {/* File Upload */}
              <div
                {...getRootProps()}
                className={`border-2 border-dashed rounded-lg p-4 text-center cursor-pointer transition-colors ${
                  isDragActive ? 'border-primary-500 bg-primary-50' : 'border-gray-300 hover:border-primary-400'
                }`}
              >
                <input {...getInputProps()} />
                <Upload className="mx-auto mb-2 text-gray-400" size={32} />
                {selectedFile ? (
                  <p className="text-sm">{selectedFile.name}</p>
                ) : (
                  <p className="text-sm">Drop image here or click to select</p>
                )}
              </div>

              <div className="flex space-x-2">
                <button
                  type="submit"
                  className="flex-1 bg-primary-600 text-white py-2 px-4 rounded-md hover:bg-primary-700"
                >
                  Add Entry
                </button>
                <button
                  type="button"
                  onClick={() => setShowAddForm(false)}
                  className="flex-1 bg-gray-300 text-gray-700 py-2 px-4 rounded-md hover:bg-gray-400"
                >
                  Cancel
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Dataset Grid */}
      {dataset.length === 0 ? (
        <div className="text-center py-12">
          <Database size={48} className="mx-auto mb-4 text-gray-400" />
          <p className="text-gray-500">No dataset entries found</p>
        </div>
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {dataset.map((entry) => (
            <div key={entry.id} className="bg-white rounded-lg shadow-md overflow-hidden">
              {entry.image_path && (
                <img
                  src={`http://localhost:5000/${entry.image_path}`}
                  alt={entry.name}
                  className="w-full h-48 object-cover"
                />
              )}
              <div className="p-4">
                <h3 className="font-semibold mb-2">{entry.name}</h3>
                <div className="text-sm text-gray-600 space-y-1">
                  <p><span className="font-medium">Plant:</span> {entry.plant_type}</p>
                  <p><span className="font-medium">Disease:</span> {entry.disease_class.replace('_', ' ')}</p>
                  <p><span className="font-medium">Type:</span> {entry.is_training ? 'Training' : 'Testing'}</p>
                  <p><span className="font-medium">Added:</span> {new Date(entry.created_at).toLocaleDateString()}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default Dataset;