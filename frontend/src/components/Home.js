import React from 'react';
import { Link } from 'react-router-dom';
import { Camera, Shield, Database, TrendingUp } from 'lucide-react';

const Home = () => {
  const features = [
    {
      icon: Camera,
      title: 'AI-Powered Detection',
      description: 'Upload plant images for instant disease detection using advanced machine learning'
    },
    {
      icon: Shield,
      title: 'Treatment Recommendations',
      description: 'Get personalized treatment and prevention strategies for identified diseases'
    },
    {
      icon: Database,
      title: 'Dataset Management',
      description: 'Build and manage your own plant disease dataset for improved accuracy'
    },
    {
      icon: TrendingUp,
      title: 'Analytics Dashboard',
      description: 'Track detection history and analyze disease patterns over time'
    }
  ];

  return (
    <div className="max-w-6xl mx-auto">
      {/* Hero Section */}
      <div className="text-center py-16">
        <h1 className="text-5xl font-bold text-gray-900 mb-6">
          Plant Disease Detection with AI
        </h1>
        <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
          Protect your crops with our advanced AI-powered plant disease detection system. 
          Get instant diagnosis and treatment recommendations for healthier plants.
        </p>
        <Link
          to="/predict"
          className="bg-primary-600 text-white px-8 py-3 rounded-lg text-lg font-semibold hover:bg-primary-700 transition-colors"
        >
          Start Detection
        </Link>
      </div>

      {/* Features Grid */}
      <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8 py-16">
        {features.map(({ icon: Icon, title, description }, index) => (
          <div key={index} className="bg-white p-6 rounded-lg shadow-md hover:shadow-lg transition-shadow">
            <div className="bg-primary-100 w-12 h-12 rounded-lg flex items-center justify-center mb-4">
              <Icon className="text-primary-600" size={24} />
            </div>
            <h3 className="text-xl font-semibold mb-2">{title}</h3>
            <p className="text-gray-600">{description}</p>
          </div>
        ))}
      </div>

      {/* Stats Section */}
      <div className="bg-white rounded-lg shadow-md p-8 text-center">
        <h2 className="text-3xl font-bold mb-8">Trusted by Farmers Worldwide</h2>
        <div className="grid md:grid-cols-3 gap-8">
          <div>
            <div className="text-4xl font-bold text-primary-600 mb-2">95%</div>
            <div className="text-gray-600">Detection Accuracy</div>
          </div>
          <div>
            <div className="text-4xl font-bold text-primary-600 mb-2">50K+</div>
            <div className="text-gray-600">Plants Analyzed</div>
          </div>
          <div>
            <div className="text-4xl font-bold text-primary-600 mb-2">24/7</div>
            <div className="text-gray-600">Available Support</div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Home;