#!/bin/bash

echo "🌱 PlantCare AI - Quick Start"
echo "=============================="

# Check if python3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install python3."
    exit 1
fi

# Check if node/npm is available
if ! command -v npm &> /dev/null; then
    echo "❌ npm not found. Please install Node.js and npm."
    exit 1
fi

cd /home/user/Desktop/plant

# Install system packages if needed
echo "📦 Installing system dependencies..."
pip3 install --user flask flask-cors flask-sqlalchemy tensorflow pillow numpy python-dotenv --break-system-packages 2>/dev/null || echo "Using existing packages"

# Start backend
echo "🚀 Starting backend..."
cd backend
mkdir -p uploads
python3 app.py &
BACKEND_PID=$!

# Wait and test backend
sleep 3
if curl -s http://localhost:5000/api/health > /dev/null; then
    echo "✅ Backend started successfully"
else
    echo "❌ Backend failed to start"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

# Start frontend
echo "🎨 Starting frontend..."
cd ../frontend
npm install --silent
npm start &
FRONTEND_PID=$!

echo ""
echo "🎉 PlantCare AI is ready!"
echo "📱 Frontend: http://localhost:3000"
echo "🔧 Backend: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop"

trap "echo 'Stopping...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT
wait