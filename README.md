# PlantCare AI - Plant Disease Detection System

A full-stack application for AI-powered plant disease detection with dataset management and analytics dashboard.

## Features

- **AI Disease Detection**: Upload plant images for instant disease identification
- **LSTM Temporal Analysis**: Predict disease trends using Long Short-Term Memory networks
- **Dataset Management**: Build and manage training datasets
- **Analytics Dashboard**: Track predictions and analyze disease patterns
- **History Tracking**: View past predictions and results
- **Pattern Recognition**: Identify recurring disease patterns over time
- **Modern UI**: Clean, responsive design with Tailwind CSS

## Tech Stack

### Backend
- Flask (Python web framework)
- SQLAlchemy (Database ORM)
- TensorFlow (Machine learning)
- **LSTM Neural Networks** (Temporal disease prediction)
- SQLite (Database)
- Scikit-learn (Data preprocessing)

### Frontend
- React 18
- Tailwind CSS
- Recharts (Analytics)
- Axios (HTTP client)
- **LSTM Dashboard** (AI prediction interface)

## Installation

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the Flask application:
```bash
python app.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will run on `http://localhost:3000`

## API Endpoints

### Core Endpoints
- `POST /api/predict` - Analyze plant image for disease detection
- `GET /api/predictions` - Get prediction history
- `POST /api/dataset` - Add dataset entry
- `GET /api/dataset` - Get dataset entries
- `GET /api/stats` - Get analytics statistics

### LSTM Endpoints
- `POST /api/lstm/train` - Train LSTM model on historical data
- `POST /api/lstm/predict` - Generate LSTM predictions
- `GET /api/lstm/patterns` - Analyze disease patterns
- `GET /api/lstm/history` - Get LSTM prediction history

## Supported Plants & Diseases

### Tomato Leaf Diseases
- Healthy
- Early Blight
- Late Blight
- Bacterial Spot
- Septoria Leaf Spot
- Mosaic Virus
- Leaf Mold
- Target Spot
- Yellow Leaf Curl Virus
- Bacterial Canker

### Potato Leaf Diseases
- Healthy
- Early Blight
- Late Blight
- Common Scab
- Black Scurf
- Pink Rot
- Powdery Scab
- Verticillium Wilt

**Note**: This system only analyzes tomato and potato leaves. Other plant types will be rejected.

## Usage

1. **Disease Detection**: Upload a plant image on the Predict page
2. **View History**: Check past predictions on the History page
3. **Manage Dataset**: Add training images on the Dataset page
4. **Analytics**: View statistics and charts on the Dashboard

## Database Schema

### Predictions Table
- id, plant_type, disease, confidence, severity, image_path, created_at

### Dataset Table
- id, name, plant_type, disease_class, image_path, is_training, created_at

### LSTM Predictions Table
- id, plant_type, predicted_confidence, trend, risk_level, sequence_data, created_at

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License