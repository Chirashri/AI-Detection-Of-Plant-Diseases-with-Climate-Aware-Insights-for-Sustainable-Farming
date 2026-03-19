import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Leaf, Camera, History, Database, BarChart3, Brain } from 'lucide-react';

const Navbar = () => {
  const location = useLocation();
  
  const navItems = [
    { path: '/', label: 'Home', icon: Leaf },
    { path: '/predict', label: 'Predict', icon: Camera },
    { path: '/history', label: 'History', icon: History },
    { path: '/dataset', label: 'Dataset', icon: Database },
    { path: '/dashboard', label: 'Dashboard', icon: BarChart3 },
    { path: '/lstm', label: 'LSTM AI', icon: Brain }
  ];

  return (
    <nav className="bg-white shadow-lg">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center py-4">
          <Link to="/" className="flex items-center space-x-2 text-primary-600 font-bold text-xl">
            <Leaf size={24} />
            <span>PlantCare AI</span>
          </Link>
          
          <div className="flex space-x-6">
            {navItems.map(({ path, label, icon: Icon }) => (
              <Link
                key={path}
                to={path}
                className={`flex items-center space-x-1 px-3 py-2 rounded-md transition-colors ${
                  location.pathname === path
                    ? 'bg-primary-100 text-primary-700'
                    : 'text-gray-600 hover:text-primary-600'
                }`}
              >
                <Icon size={18} />
                <span>{label}</span>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;