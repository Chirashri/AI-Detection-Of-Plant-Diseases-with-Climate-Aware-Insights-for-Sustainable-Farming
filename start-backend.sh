#!/bin/bash
cd /home/user/Desktop/plant/backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv --system-site-packages
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt --break-system-packages 2>/dev/null || pip install -r requirements.txt

# Create uploads directory
mkdir -p uploads

# Start the Flask app
echo "Starting backend server on http://localhost:5000"
python3 app.py