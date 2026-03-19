# PlantCare AI - Technical Overview

## Project Architecture

**Full-Stack Plant Disease Detection System** with AI-powered image analysis, dataset management, and analytics dashboard.

```
┌─────────────────┐    HTTP/REST API    ┌─────────────────┐
│   React Frontend │ ◄─────────────────► │  Flask Backend  │
│   (Port 3000)    │                     │   (Port 5000)   │
└─────────────────┘                     └─────────────────┘
                                                   │
                                                   ▼
                                         ┌─────────────────┐
                                         │ SQLite Database │
                                         │ + File Storage  │
                                         └─────────────────┘
```

## Technology Stack & Why

### Backend (Flask + Python)
- **Flask**: Lightweight web framework - fast development, minimal overhead
- **SQLAlchemy**: Database ORM - handles SQL operations, migrations easily
- **TensorFlow**: ML framework - industry standard for image classification
- **SQLite**: Database - zero-config, file-based, perfect for development
- **Pillow**: Image processing - handles image uploads, resizing, format conversion

### Frontend (React + Modern Tools)
- **React 18**: Component-based UI - reusable components, efficient rendering
- **Tailwind CSS**: Utility-first CSS - rapid styling, consistent design
- **Axios**: HTTP client - handles API calls with interceptors, error handling
- **React Router**: Navigation - single-page app routing
- **Recharts**: Charts library - responsive analytics visualizations

## How It Works

### 1. Image Upload & Processing
```python
# Backend receives image → processes → predicts
@app.route('/api/predict', methods=['POST'])
def predict():
    image = request.files['image']
    # Resize to 224x224, normalize pixels
    processed = preprocess_image(image)
    # TensorFlow model prediction
    prediction = model.predict(processed)
    return jsonify(results)
```

### 2. Database Operations
```python
# SQLAlchemy models for data persistence
class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    plant_type = db.Column(db.String(50))
    disease = db.Column(db.String(100))
    confidence = db.Column(db.Float)
    created_at = db.Column(db.DateTime)
```

### 3. Frontend State Management
```javascript
// React hooks for state management
const [predictions, setPredictions] = useState([]);
const [loading, setLoading] = useState(false);

// API integration
const uploadImage = async (file) => {
    const formData = new FormData();
    formData.append('image', file);
    const response = await axios.post('/api/predict', formData);
    setPredictions(prev => [...prev, response.data]);
};
```

## Key Features Implementation

### AI Disease Detection
- **Model**: Pre-trained CNN for plant disease classification
- **Classes**: Potato/Tomato diseases (Healthy, Early Blight, Late Blight, Bacterial Spot)
- **Process**: Image → Preprocessing → Model Inference → Confidence Score

### Dataset Management
- **Purpose**: Build training datasets for model improvement
- **Storage**: File system + database metadata
- **Features**: Upload, categorize, label images

### Analytics Dashboard
- **Charts**: Disease distribution, prediction trends over time
- **Data**: Aggregated from prediction history
- **Visualization**: Recharts for responsive charts

### History Tracking
- **Storage**: All predictions saved to database
- **Features**: Filter by date, plant type, disease
- **Purpose**: Track model performance, user patterns

## File Structure
```
plant/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── models.py           # Database models
│   ├── requirements.txt    # Python dependencies
│   └── uploads/           # Image storage
├── frontend/
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── App.js        # Main app component
│   │   └── api.js        # API integration
│   └── package.json      # Node dependencies
└── run.sh               # Start both servers
```

## API Endpoints
- `POST /api/predict` - Disease detection from image
- `GET /api/predictions` - Fetch prediction history
- `POST /api/dataset` - Add dataset entry
- `GET /api/dataset` - Get dataset entries
- `GET /api/stats` - Analytics data

## Why This Architecture?

1. **Separation of Concerns**: Frontend handles UI, backend handles AI/data
2. **Scalability**: Can deploy frontend/backend independently
3. **Development Speed**: Hot reload for both React and Flask
4. **Maintainability**: Clear API contracts, modular components
5. **Technology Fit**: Python excellent for AI, React for modern UIs

## Running the Application
```bash
# Start both servers
./run.sh

# Or individually
cd backend && python3 app.py    # Backend: localhost:5000
cd frontend && npm start         # Frontend: localhost:3000
```

The system provides a complete workflow: upload plant images → AI analysis → results storage → analytics visualization.