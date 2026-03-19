from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
import io
import base64
import os
from datetime import datetime
from config import Config
from models import db, Prediction, Dataset
import tensorflow as _tf

app = Flask(__name__)
app.config.from_object(Config)
CORS(app, origins=['http://localhost:3000'], supports_credentials=True)
db.init_app(app)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

DISEASE_CLASSES = {
    'potato': ['healthy', 'early_blight', 'late_blight'],
    'tomato': ['healthy', 'early_blight', 'late_blight', 'bacterial_spot']
}

class PlantDiseaseDetector:
    def __init__(self):
        print("PlantDiseaseDetector initialized")
    
    def detect_plant_type(self, image):
        img_array = np.array(image)
        
        # Enhanced plant detection
        green_ratio = np.mean(img_array[:,:,1]) / 255.0
        red_ratio = np.mean(img_array[:,:,0]) / 255.0
        
        # Basic validation
        if green_ratio < 0.15:
            return 'other', 0.1
        
        # Simple but effective heuristics
        if red_ratio > 0.25 or green_ratio < 0.35:
            return 'tomato', 0.78
        else:
            return 'potato', 0.82
    
    def analyze_disease_symptoms(self, image):
        img_array = np.array(image)
        
        # Enhanced contrast for better analysis
        enhancer = ImageEnhance.Contrast(image)
        enhanced_img = enhancer.enhance(1.8)
        enhanced_array = np.array(enhanced_img)
        
        # Color channel analysis
        green_channel = enhanced_array[:,:,1]
        red_channel = enhanced_array[:,:,0]
        
        # Calculate statistics
        green_mean = np.mean(green_channel)
        green_std = np.std(green_channel)
        
        # Disease indicators
        dark_threshold = green_mean - (2.0 * green_std)
        dark_spots = green_channel < dark_threshold
        dark_spot_ratio = np.sum(dark_spots) / dark_spots.size
        
        # Brown/diseased areas
        brown_mask = (red_channel > green_channel * 1.2)
        brown_ratio = np.sum(brown_mask) / brown_mask.size
        
        # Color variation (healthy leaves are more uniform)
        color_variation = green_std / green_mean if green_mean > 0 else 0
        
        # Disease classification
        if dark_spot_ratio > 0.08:  # Significant dark spots
            return {
                'has_disease': True,
                'disease_type': 'early_blight',
                'confidence': min(0.92, 0.65 + dark_spot_ratio * 4),
                'severity': 'high' if dark_spot_ratio > 0.15 else 'medium'
            }
        elif brown_ratio > 0.12:  # Brown patches
            return {
                'has_disease': True,
                'disease_type': 'late_blight',
                'confidence': min(0.90, 0.70 + brown_ratio * 3),
                'severity': 'high' if brown_ratio > 0.20 else 'medium'
            }
        elif color_variation > 0.30:  # High variation suggests disease
            return {
                'has_disease': True,
                'disease_type': 'bacterial_spot',
                'confidence': min(0.85, 0.60 + color_variation * 2),
                'severity': 'medium'
            }
        else:
            return {
                'has_disease': False,
                'disease_type': 'healthy',
                'confidence': 0.88,
                'severity': 'low'
            }
    
    def predict_disease(self, image, plant_type=None):
        try:
            # Detect plant type if not provided
            if not plant_type:
                detected_plant, plant_confidence = self.detect_plant_type(image)
                if detected_plant == 'other' or plant_confidence < 0.5:
                    return {
                        'error': 'not_plant',
                        'message': 'Please upload a clear image of a potato or tomato leaf'
                    }
                plant_type = detected_plant
            
            # Analyze for diseases
            disease_analysis = self.analyze_disease_symptoms(image)
            
            # Get final disease classification
            if disease_analysis['has_disease']:
                predicted_class = disease_analysis['disease_type']
                
                # Ensure disease exists for this plant type
                if predicted_class not in DISEASE_CLASSES[plant_type]:
                    if predicted_class == 'bacterial_spot' and plant_type == 'potato':
                        predicted_class = 'early_blight'
            else:
                predicted_class = 'healthy'
            
            return {
                'plant_type': plant_type,
                'disease': predicted_class,
                'confidence': disease_analysis['confidence'],
                'severity': disease_analysis['severity']
            }
            
        except Exception as e:
            print(f"Error in predict_disease: {e}")
            return {
                'error': 'analysis_failed',
                'message': 'Failed to analyze image. Please try again.'
            }

detector = PlantDiseaseDetector()

@app.route('/api/predict', methods=['POST'])
def predict_disease():
    try:
        data = request.json
        if not data or 'image' not in data:
            return jsonify({'success': False, 'error': 'No image data provided'}), 400
        
        image_data = data['image'].split(',')[1]
        plant_type = data.get('plant_type')
        
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        
        result = detector.predict_disease(image, plant_type)
        
        if 'error' in result:
            return jsonify({
                'success': False,
                'error': result['error'],
                'message': result['message']
            })
        
        # Save image
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        image_filename = f"{result['plant_type']}_{timestamp}.jpg"
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
        image.save(image_path)
        
        # Save to database
        prediction = Prediction(
            plant_type=result['plant_type'],
            disease=result['disease'],
            confidence=result['confidence'],
            severity=result['severity'],
            image_path=image_path
        )
        db.session.add(prediction)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'result': result,
            'recommendations': get_recommendations(result),
            'prediction_id': prediction.id
        })
    
    except Exception as e:
        print(f"Error in predict endpoint: {e}")
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/predictions', methods=['GET'])
def get_predictions():
    predictions = Prediction.query.order_by(Prediction.created_at.desc()).all()
    return jsonify([p.to_dict() for p in predictions])

@app.route('/api/dataset', methods=['POST'])
def add_dataset():
    try:
        data = request.json
        dataset_entry = Dataset(
            name=data['name'],
            plant_type=data['plant_type'],
            disease_class=data['disease_class'],
            is_training=data.get('is_training', True)
        )
        
        if 'image' in data and data['image']:
            image_data = data['image'].split(',')[1]
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes))
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            image_filename = f"dataset_{timestamp}.jpg"
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
            image.save(image_path)
            dataset_entry.image_path = image_path
        
        db.session.add(dataset_entry)
        db.session.commit()
        
        return jsonify({'success': True, 'dataset_id': dataset_entry.id})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/dataset', methods=['GET'])
def get_dataset():
    dataset = Dataset.query.order_by(Dataset.created_at.desc()).all()
    return jsonify([d.to_dict() for d in dataset])

@app.route('/api/stats', methods=['GET'])
def get_stats():
    total_predictions = Prediction.query.count()
    total_dataset = Dataset.query.count()
    
    disease_counts = db.session.query(
        Prediction.disease, 
        db.func.count(Prediction.disease)
    ).group_by(Prediction.disease).all()
    
    plant_counts = db.session.query(
        Prediction.plant_type, 
        db.func.count(Prediction.plant_type)
    ).group_by(Prediction.plant_type).all()
    
    return jsonify({
        'total_predictions': total_predictions,
        'total_dataset': total_dataset,
        'disease_distribution': dict(disease_counts),
        'plant_distribution': dict(plant_counts)
    })

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Backend is running'})

def get_recommendations(result):
    disease = result['disease']
    plant_type = result['plant_type']
    
    recommendations = {
        'early_blight': {
            'treatment': f'Early Blight detected in {plant_type}. Apply fungicide spray immediately and repeat every 7-10 days.',
            'medicines': [
                'Chlorothalonil 720 SC @ 2ml/L water',
                'Mancozeb 75% WP @ 2g/L water', 
                'Copper Oxychloride 50% WP @ 3g/L water',
                'Azoxystrobin 23% SC @ 1ml/L water'
            ],
            'prevention': 'Remove infected leaves, improve air circulation, avoid overhead watering, practice crop rotation',
            'improvement': 'Apply balanced fertilizer, mulch around plants, ensure proper plant spacing, monitor regularly'
        },
        'late_blight': {
            'treatment': f'URGENT: Late Blight detected in {plant_type}. This spreads rapidly - treat immediately!',
            'medicines': [
                'Metalaxyl-M + Mancozeb @ 2.5g/L water',
                'Dimethomorph + Mancozeb @ 2g/L water',
                'Cymoxanil + Mancozeb @ 2g/L water',
                'Fosetyl Aluminium @ 2.5g/L water'
            ],
            'prevention': 'Use disease-free seeds, ensure good drainage, avoid wet conditions, remove infected plants immediately',
            'improvement': 'Destroy infected plant debris, improve soil drainage, use resistant varieties, monitor weather conditions'
        },
        'bacterial_spot': {
            'treatment': f'Bacterial Spot detected in {plant_type}. Apply copper-based bactericide.',
            'medicines': [
                'Copper Hydroxide 77% WP @ 3g/L water',
                'Streptomycin + Tetracycline @ 0.5g/L water',
                'Copper Oxychloride 50% WP @ 3g/L water',
                'Kasugamycin 3% SL @ 2ml/L water'
            ],
            'prevention': 'Use pathogen-free seeds, avoid overhead irrigation, disinfect tools, practice good sanitation',
            'improvement': 'Remove infected parts, improve air circulation, use drip irrigation, avoid high nitrogen'
        },
        'healthy': {
            'treatment': 'Plant appears healthy. Continue preventive care.',
            'medicines': [
                'Neem oil @ 5ml/L water (preventive)',
                'Trichoderma viride @ 5g/L (soil application)',
                'Seaweed extract @ 2ml/L (plant strengthener)'
            ],
            'prevention': 'Regular monitoring, proper spacing, balanced nutrition, good sanitation practices',
            'improvement': 'Maintain optimal watering, apply organic matter, ensure adequate nutrition'
        }
    }
    
    return recommendations.get(disease, {
        'treatment': 'Disease not clearly identified',
        'medicines': ['Consult agricultural expert'],
        'prevention': 'Good agricultural practices',
        'improvement': 'Regular monitoring and care'
    })


@app.route('/api/gradcam', methods=['POST'])
def gradcam_overlay():
    """Generate a Grad-CAM overlay for an uploaded image and return base64 PNG.

    Request JSON: { 'image': 'data:image/jpeg;base64,...', 'model_path': optional }
    """
    try:
        data = request.json
        if not data or 'image' not in data:
            return jsonify({'success': False, 'error': 'No image provided'}), 400

        # Ensure TensorFlow and gradcam utilities are available
        try:
            import tensorflow as tf
            from gradcam import make_gradcam_heatmap, save_and_overlay_heatmap
        except Exception as e:
            return jsonify({'success': False, 'error': 'Required ML packages not available', 'detail': str(e)}), 500

        image_data = data['image'].split(',')[1]
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes)).convert('RGB')

        # Save uploaded image to uploads dir
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'gradcam_input_{timestamp}.jpg'
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image.save(input_path)

        # Choose model: either provided or latest .h5 in backend/models
        model_path = data.get('model_path')
        if not model_path:
            models_dir = os.path.join(os.path.dirname(__file__), 'models')
            if not os.path.isdir(models_dir):
                return jsonify({'success': False, 'error': 'No models directory found on server'}), 500
            h5_files = [os.path.join(models_dir, f) for f in os.listdir(models_dir) if f.endswith('.h5')]
            if not h5_files:
                return jsonify({'success': False, 'error': 'No model files (.h5) found in models directory'}), 500
            model_path = max(h5_files, key=os.path.getmtime)

        # Load model
        model = tf.keras.models.load_model(model_path)

        # Prepare image array for model (resize to 224x224)
        import cv2
        img = cv2.imread(input_path)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img_resized = cv2.resize(img_rgb, (224, 224))
        img_array = np.expand_dims(img_resized.astype('float32'), axis=0)

        heatmap = make_gradcam_heatmap(img_array, model)

        out_filename = f'gradcam_overlay_{timestamp}.png'
        out_path = os.path.join(app.config['UPLOAD_FOLDER'], out_filename)
        save_and_overlay_heatmap(input_path, heatmap, out_path)

        # Return overlay as base64
        with open(out_path, 'rb') as f:
            overlay_bytes = f.read()
        overlay_b64 = 'data:image/png;base64,' + base64.b64encode(overlay_bytes).decode('utf-8')

        return jsonify({'success': True, 'overlay': overlay_b64, 'model_used': os.path.basename(model_path)})

    except Exception as e:
        print(f"Error in gradcam endpoint: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    print("Starting PlantCare AI Backend (Simplified Version)...")
    print("Backend available at: http://localhost:5000")
    app.run(debug=True, port=5000, host='0.0.0.0')