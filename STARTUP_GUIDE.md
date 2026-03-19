# PlantCare AI - Startup Guide

## Quick Start (Recommended)

### Step 1: Start Backend
```bash
cd /home/user/Desktop/plant
./start-backend.sh
```

### Step 2: Start Frontend (New Terminal)
```bash
cd /home/user/Desktop/plant/frontend
npm install
npm start
```

### Step 3: Test the Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

## Troubleshooting

### Backend Issues

1. **Check if backend is running:**
   ```bash
   python3 test-backend.py
   ```

2. **Manual backend start:**
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python app.py
   ```

3. **Common errors:**
   - `ModuleNotFoundError`: Run `pip install -r requirements.txt`
   - `Port already in use`: Kill process on port 5000: `sudo lsof -ti:5000 | xargs kill -9`

### Frontend Issues

1. **Network Error:**
   - Ensure backend is running on port 5000
   - Check browser console for CORS errors
   - Verify API calls in Network tab

2. **Dependencies:**
   ```bash
   cd frontend
   rm -rf node_modules package-lock.json
   npm install
   ```

## Features Overview

### 🔍 **Auto Plant Detection**
- Upload any leaf image
- System automatically detects if it's potato/tomato
- Rejects non-plant images with "re-upload" message

### 🏥 **Comprehensive Disease Analysis**
- Disease identification with confidence scores
- Specific medicine recommendations
- Prevention strategies
- Improvement steps

### 📊 **Complete Dataset Storage**
- All predictions stored in SQLite database
- Image files saved locally
- Analytics and history tracking

## Supported Diseases & Treatments

### Potato
- **Healthy**: No treatment needed
- **Early Blight**: Copper-based fungicides
- **Late Blight**: Systemic fungicides

### Tomato  
- **Healthy**: Preventive care
- **Early Blight**: Copper treatments
- **Late Blight**: Immediate fungicide application
- **Bacterial Spot**: Copper bactericides

## API Endpoints

- `GET /api/health` - Backend health check
- `POST /api/predict` - Disease detection (auto plant type)
- `GET /api/predictions` - History
- `POST /api/dataset` - Add training data
- `GET /api/stats` - Analytics

## File Structure
```
plant/
├── backend/           # Flask API
├── frontend/          # React app  
├── start-backend.sh   # Backend launcher
├── test-backend.py    # Backend tester
└── README.md         # Documentation
```