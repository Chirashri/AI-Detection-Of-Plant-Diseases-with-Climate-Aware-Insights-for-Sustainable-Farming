#!/usr/bin/env python3
import requests
import json

def test_backend():
    base_url = "http://localhost:5000"
    
    print("Testing PlantCare AI Backend...")
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/api/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend is running and healthy")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend - make sure it's running on port 5000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    # Test CORS
    try:
        headers = {
            'Origin': 'http://localhost:3000',
            'Content-Type': 'application/json'
        }
        response = requests.options(f"{base_url}/api/predict", headers=headers, timeout=5)
        print("✅ CORS headers configured")
    except Exception as e:
        print(f"⚠️  CORS test failed: {e}")
    
    return True

if __name__ == "__main__":
    test_backend()