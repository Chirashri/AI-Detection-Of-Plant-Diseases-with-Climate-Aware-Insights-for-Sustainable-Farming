import React, { useState, useCallback, useEffect } from 'react';
import { useDropzone } from 'react-dropzone';
import { predictDisease, healthCheck } from '../api';
import { Upload, Loader, AlertCircle, CheckCircle, Wifi, WifiOff } from 'lucide-react';

const Predict = () => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [backendStatus, setBackendStatus] = useState('checking');
  const [plantOverride, setPlantOverride] = useState('auto');

  useEffect(() => {
    checkBackendHealth();
  }, []);

  const checkBackendHealth = async () => {
    try {
      await healthCheck();
      setBackendStatus('connected');
    } catch (error) {
      setBackendStatus('disconnected');
    }
  };

  const onDrop = useCallback((acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setSelectedFile(file);
      setError(null);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpeg', '.jpg', '.png']
    },
    multiple: false
  });

  const handlePredict = async () => {
    if (!selectedFile) {
      setError('Please select an image first');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const reader = new FileReader();
      reader.onload = async (e) => {
        const base64Image = e.target.result;
        
        const requestData = { image: base64Image };
        if (plantOverride !== 'auto') {
          requestData.plant_type = plantOverride;
        }
        
        const response = await predictDisease(requestData);

        if (response.data.success) {
          setPrediction(response.data);
        } else {
          if (response.data.error === 'not_plant') {
            setError('Please upload a clear image of a potato or tomato leaf. The uploaded image does not appear to be a valid plant leaf.');
          } else {
            setError(response.data.message || response.data.error);
          }
        }
        setLoading(false);
      };
      reader.readAsDataURL(selectedFile);
    } catch (err) {
      if (err.code === 'ECONNABORTED') {
        setError('Request timeout. Please try again.');
      } else if (err.response) {
        setError(`Server error: ${err.response.data?.message || err.response.statusText}`);
      } else {
        setError('Cannot connect to backend. Please ensure the backend server is running.');
      }
      setLoading(false);
    }
  };

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'high': return 'text-red-600 bg-red-100';
      case 'medium': return 'text-yellow-600 bg-yellow-100';
      case 'low': return 'text-green-600 bg-green-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  return (
    <div className="max-w-4xl mx-auto">
      <div className="flex items-center justify-center mb-4">
        <h1 className="text-3xl font-bold text-center mr-4">Plant Disease Detection</h1>
        <div className={`flex items-center px-3 py-1 rounded-full text-sm ${
          backendStatus === 'connected' ? 'bg-green-100 text-green-700' :
          backendStatus === 'disconnected' ? 'bg-red-100 text-red-700' :
          'bg-yellow-100 text-yellow-700'
        }`}>
          {backendStatus === 'connected' ? <Wifi size={16} className="mr-1" /> :
           backendStatus === 'disconnected' ? <WifiOff size={16} className="mr-1" /> :
           <Loader size={16} className="mr-1 animate-spin" />}
          {backendStatus === 'connected' ? 'Connected' :
           backendStatus === 'disconnected' ? 'Backend Offline' :
           'Checking...'}
        </div>
      </div>
      
      {backendStatus === 'disconnected' && (
        <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg">
          <p className="text-red-700 text-sm">
            <strong>Backend Not Running:</strong> Please start the backend server:
            <code className="block mt-1 p-2 bg-red-100 rounded text-xs">cd backend && ./start-backend.sh</code>
          </p>
        </div>
      )}
      
      <div className="grid lg:grid-cols-2 gap-8">
        {/* Upload Section */}
        <div className="bg-white rounded-lg shadow-md p-6">
          <h2 className="text-xl font-semibold mb-4">Upload Plant Image</h2>
          
          {/* Plant Type Override */}
          <div className="mb-4">
            <div className="bg-blue-50 border border-blue-200 rounded-md p-3">
              <p className="text-sm text-blue-700 mb-2">
                <span className="font-medium">Auto-Detection:</span> System will identify plant type automatically
              </p>
              <div className="flex items-center space-x-4">
                <label className="flex items-center">
                  <input
                    type="radio"
                    name="plantOverride"
                    value="auto"
                    checked={plantOverride === 'auto'}
                    onChange={(e) => setPlantOverride(e.target.value)}
                    className="mr-1"
                  />
                  <span className="text-sm">Auto-detect</span>
                </label>
                <label className="flex items-center">
                  <input
                    type="radio"
                    name="plantOverride"
                    value="potato"
                    checked={plantOverride === 'potato'}
                    onChange={(e) => setPlantOverride(e.target.value)}
                    className="mr-1"
                  />
                  <span className="text-sm">Force Potato</span>
                </label>
                <label className="flex items-center">
                  <input
                    type="radio"
                    name="plantOverride"
                    value="tomato"
                    checked={plantOverride === 'tomato'}
                    onChange={(e) => setPlantOverride(e.target.value)}
                    className="mr-1"
                  />
                  <span className="text-sm">Force Tomato</span>
                </label>
              </div>
            </div>
          </div>

          {/* File Upload */}
          <div
            {...getRootProps()}
            className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
              isDragActive ? 'border-primary-500 bg-primary-50' : 'border-gray-300 hover:border-primary-400'
            }`}
          >
            <input {...getInputProps()} />
            <Upload className="mx-auto mb-4 text-gray-400" size={48} />
            {selectedFile ? (
              <div>
                <p className="text-sm font-medium">{selectedFile.name}</p>
                <p className="text-xs text-gray-500">Click to change image</p>
              </div>
            ) : (
              <div>
                <p className="text-sm font-medium">Drop an image here, or click to select</p>
                <p className="text-xs text-gray-500">Supports JPG, PNG files</p>
              </div>
            )}
          </div>

          {/* Preview */}
          {selectedFile && (
            <div className="mt-4">
              <img
                src={URL.createObjectURL(selectedFile)}
                alt="Preview"
                className="w-full h-48 object-cover rounded-lg"
              />
            </div>
          )}

          {/* Predict Button */}
          <button
            onClick={handlePredict}
            disabled={!selectedFile || loading || backendStatus !== 'connected'}
            className="w-full mt-4 bg-primary-600 text-white py-2 px-4 rounded-md hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
          >
            {loading ? (
              <>
                <Loader className="animate-spin mr-2" size={20} />
                Analyzing...
              </>
            ) : backendStatus !== 'connected' ? (
              'Backend Offline'
            ) : (
              'Analyze Plant'
            )}
          </button>

          {/* Error Message */}
          {error && (
            <div className="mt-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded-md flex items-center">
              <AlertCircle className="mr-2" size={20} />
              {error}
            </div>
          )}
        </div>

        {/* Results Section */}
        <div className="bg-white rounded-lg shadow-md p-6">
          <h2 className="text-xl font-semibold mb-4">Analysis Results</h2>
          
          {prediction ? (
            <div className="space-y-4">
              {/* Plant Type Detection */}
              <div className="p-4 border rounded-lg mb-4">
                <div className="flex items-center mb-2">
                  <CheckCircle className="text-blue-500 mr-2" size={20} />
                  <h3 className="font-semibold">Plant Identified</h3>
                </div>
                <p className="text-lg font-medium capitalize">{prediction.result.plant_type} Leaf</p>
              </div>

              {/* Disease Detection */}
              <div className="p-4 border rounded-lg">
                <div className="flex items-center mb-2">
                  <CheckCircle className="text-green-500 mr-2" size={20} />
                  <h3 className="font-semibold">Disease Analysis</h3>
                </div>
                <p className="text-lg font-medium capitalize">{prediction.result.disease.replace('_', ' ')}</p>
                <p className="text-sm text-gray-600">Confidence: {(prediction.result.confidence * 100).toFixed(1)}%</p>
                <span className={`inline-block px-2 py-1 rounded-full text-xs font-medium mt-2 ${getSeverityColor(prediction.result.severity)}`}>
                  {prediction.result.severity.toUpperCase()} SEVERITY
                </span>
              </div>

              {/* Recommendations */}
              <div className="p-4 border rounded-lg">
                <h3 className="font-semibold mb-3">Treatment & Care Guide</h3>
                <div className="space-y-3">
                  <div>
                    <p className="text-sm font-medium text-gray-700 mb-1">💊 Treatment:</p>
                    <p className="text-sm bg-red-50 p-2 rounded">{prediction.recommendations.treatment}</p>
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-700 mb-1">💉 Recommended Medicines:</p>
                    <ul className="text-sm bg-blue-50 p-2 rounded">
                      {prediction.recommendations.medicines.map((medicine, index) => (
                        <li key={index} className="mb-1">• {medicine}</li>
                      ))}
                    </ul>
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-700 mb-1">🛡️ Prevention:</p>
                    <p className="text-sm bg-yellow-50 p-2 rounded">{prediction.recommendations.prevention}</p>
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-700 mb-1">🌱 Improvement Steps:</p>
                    <p className="text-sm bg-green-50 p-2 rounded">{prediction.recommendations.improvement}</p>
                  </div>
                </div>
              </div>
            </div>
          ) : (
            <div className="text-center text-gray-500 py-8">
              <Upload size={48} className="mx-auto mb-4 opacity-50" />
              <p>Upload and analyze an image to see results</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Predict;