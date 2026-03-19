# LSTM Integration for PlantCare AI

## Overview
LSTM (Long Short-Term Memory) neural networks have been integrated into the PlantCare AI system for temporal disease prediction and pattern analysis.

## Features Added

### 1. LSTM Model (`lstm_model.py`)
- **Temporal Analysis**: Analyzes disease progression patterns over time
- **Sequence Processing**: Uses 7-day sequences of prediction data
- **Feature Engineering**: Extracts confidence, severity, plant type, and disease features
- **Trend Prediction**: Predicts future disease confidence levels and trends

### 2. Database Model (`LSTMPrediction`)
- Stores LSTM predictions with trend analysis
- Tracks prediction confidence, risk levels, and temporal patterns
- Links to original prediction sequences

### 3. API Endpoints
- `POST /api/lstm/train` - Train LSTM model on historical data
- `POST /api/lstm/predict` - Generate LSTM predictions for plant types
- `GET /api/lstm/patterns` - Analyze disease patterns
- `GET /api/lstm/history` - Retrieve LSTM prediction history

### 4. Frontend Dashboard (`LSTMDashboard.js`)
- Interactive LSTM model training interface
- Real-time prediction visualization
- Disease pattern analysis charts
- Trend monitoring and risk assessment

## How LSTM Works in PlantCare AI

### Data Flow
1. **Input**: Historical prediction sequences (7 days)
2. **Features**: Confidence, severity, plant type, disease type
3. **Processing**: LSTM layers with dropout for regularization
4. **Output**: Predicted confidence and trend direction

### Model Architecture
```
LSTM(50) → Dropout(0.2) → LSTM(50) → Dropout(0.2) → Dense(25) → Dense(1)
```

### Training Process
- Minimum 10 predictions required
- Auto-training every 5 new predictions
- Validation split: 20%
- Epochs: 50, Batch size: 32

## Usage

### 1. Train LSTM Model
```bash
# Via API
curl -X POST http://localhost:5000/api/lstm/train

# Via Frontend
Navigate to /lstm → Click "Train LSTM Model"
```

### 2. Make Predictions
```bash
# Via API
curl -X POST http://localhost:5000/api/lstm/predict \
  -H "Content-Type: application/json" \
  -d '{"plant_type": "tomato"}'

# Via Frontend
Navigate to /lstm → Select plant type → Click "Predict Trend"
```

### 3. View Analysis
- **Trend Charts**: Visualize prediction confidence over time
- **Pattern Analysis**: Disease frequency and confidence patterns
- **Risk Assessment**: High/Medium/Low risk categorization

## Benefits

### 1. Predictive Insights
- Forecast disease progression trends
- Early warning system for disease outbreaks
- Seasonal pattern recognition

### 2. Improved Decision Making
- Data-driven crop management decisions
- Preventive treatment recommendations
- Resource allocation optimization

### 3. Pattern Recognition
- Identify recurring disease patterns
- Understand plant-specific vulnerabilities
- Track treatment effectiveness over time

## Technical Implementation

### Dependencies Added
```
scikit-learn==1.3.0  # Data preprocessing
joblib==1.3.2        # Model persistence
```

### File Structure
```
backend/
├── lstm_model.py           # LSTM implementation
├── models.py              # Database models (updated)
├── app.py                 # API endpoints (updated)
└── requirements.txt       # Dependencies (updated)

frontend/src/components/
├── LSTMDashboard.js       # LSTM interface
├── Navbar.js              # Navigation (updated)
└── App.js                 # Routing (updated)
```

## Future Enhancements

### 1. Advanced Features
- Multi-step ahead predictions
- Seasonal decomposition
- Weather data integration
- Treatment effectiveness tracking

### 2. Model Improvements
- Attention mechanisms
- Ensemble methods
- Transfer learning
- Real-time model updates

### 3. Visualization Enhancements
- Interactive time series plots
- Heatmaps for disease hotspots
- Predictive confidence intervals
- Alert systems for high-risk periods

## Getting Started

1. **Install Dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Start Backend**:
   ```bash
   python app.py
   ```

3. **Start Frontend**:
   ```bash
   cd frontend
   npm start
   ```

4. **Access LSTM Dashboard**:
   Navigate to `http://localhost:3000/lstm`

The LSTM integration provides powerful temporal analysis capabilities, enabling predictive disease management and data-driven agricultural decisions.