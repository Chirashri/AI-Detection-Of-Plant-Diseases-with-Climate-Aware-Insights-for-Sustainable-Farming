import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './components/Home';
import Predict from './components/Predict';
import History from './components/History';
import Dataset from './components/Dataset';
import Dashboard from './components/Dashboard';
import LSTMDashboard from './components/LSTMDashboard';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <main className="container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/predict" element={<Predict />} />
            <Route path="/history" element={<History />} />
            <Route path="/dataset" element={<Dataset />} />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/lstm" element={<LSTMDashboard />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;