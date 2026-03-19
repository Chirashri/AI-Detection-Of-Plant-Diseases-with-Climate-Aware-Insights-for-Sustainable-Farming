# from flask import Flask, request, jsonify, send_from_directory
# from flask_cors import CORS
# import tensorflow as tf
# import numpy as np
# from PIL import Image
# import io
# import base64
# import os
# from datetime import datetime
# from config import Config
# from models import db, Prediction, Dataset, LSTMPrediction
# from lstm_model import lstm_predictor
# import json

# app = Flask(__name__)
# app.config.from_object(Config)
# CORS(app, origins=['http://localhost:3000'], supports_credentials=True)
# db.init_app(app)

# # Create upload directory
# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# from disease_database import TOMATO_POTATO_DISEASES, get_disease_info, get_all_diseases_for_plant

# # Disease classes for potato and tomato (comprehensive)
# DISEASE_CLASSES = {
#     'potato': list(TOMATO_POTATO_DISEASES['potato'].keys()),
#     'tomato': list(TOMATO_POTATO_DISEASES['tomato'].keys())
# }

# # Plant detection classes
# PLANT_CLASSES = ['potato', 'tomato', 'other']

# class PlantDiseaseDetector:
#     def __init__(self):
#         # Simple mock model for demo - replace with trained model later
#         self.model = None
#         print("PlantDiseaseDetector initialized (mock mode)")
    
#     def preprocess_image(self, image):
#         image = image.resize((224, 224))
#         image_array = np.array(image) / 255.0
#         return np.expand_dims(image_array, axis=0)
    
#     def detect_plant_type(self, image):
#         """Strict tomato/potato leaf detection - reject other plants"""
#         img_array = np.array(image)
        
#         # Basic plant validation
#         green_ratio = np.mean(img_array[:,:,1]) / 255.0
#         red_ratio = np.mean(img_array[:,:,0]) / 255.0
#         blue_ratio = np.mean(img_array[:,:,2]) / 255.0
        
#         # Reject if not plant-like
#         if green_ratio < 0.15 or (red_ratio < 0.1 and green_ratio < 0.2 and blue_ratio < 0.1):
#             return 'other', 0.0
        
#         # Advanced leaf shape analysis for tomato/potato only
#         from PIL import ImageFilter
        
#         # Edge detection for leaf morphology
#         edge_img = image.filter(ImageFilter.FIND_EDGES)
#         edge_array = np.array(edge_img.convert('L'))
#         edge_density = np.mean(edge_array) / 255.0
        
#         # Leaf texture analysis
#         gray_array = np.array(image.convert('L'))
#         texture_variance = np.var(gray_array) / (255.0 ** 2)
        
#         # Color characteristics specific to tomato/potato leaves
#         green_std = np.std(img_array[:,:,1]) / 255.0
        
#         # More lenient validation for tomato/potato leaf characteristics
#         is_valid_leaf = (
#             0.15 < green_ratio < 0.9 and  # Proper green content (more lenient)
#             edge_density > 0.02 and       # Has leaf structure (more lenient)
#             texture_variance > 0.01       # Has natural texture (more lenient)
#         )
        
#         if not is_valid_leaf:
#             return 'other', 0.0
        
#         # Tomato vs Potato classification
#         tomato_score = 0
#         potato_score = 0
        
#         # Tomato leaves: more serrated, higher edge density
#         if edge_density > 0.15:
#             tomato_score += 2
#         else:
#             potato_score += 1
        
#         # Texture patterns
#         if texture_variance > 0.08:
#             tomato_score += 1.5
#         else:
#             potato_score += 1
        
#         # Color undertones
#         if red_ratio > 0.22:
#             tomato_score += 1
#         else:
#             potato_score += 0.5
        
#         # Final classification with confidence
#         if tomato_score > potato_score:
#             confidence = min(0.85, 0.6 + (tomato_score - potato_score) * 0.1)
#             return 'tomato', confidence
#         else:
#             confidence = min(0.85, 0.6 + (potato_score - tomato_score) * 0.1)
#             return 'potato', confidence
    
#     def predict_disease(self, image, plant_type=None):
#         # First detect plant type if not provided
#         if not plant_type:
#             detected_plant, plant_confidence = self.detect_plant_type(image)
#             if detected_plant == 'other' or plant_confidence < 0.5:
#                 return {
#                     'error': 'invalid_plant',
#                     'message': 'This system only analyzes tomato and potato leaves. Please upload a clear image of a tomato or potato leaf.'
#                 }
#             plant_type = detected_plant
        
#         # Analyze image for disease symptoms using advanced computer vision
#         disease_analysis = self._analyze_disease_symptoms(image)
        
#         # Get disease classification from analysis
#         if disease_analysis['has_disease']:
#             predicted_class = disease_analysis['disease']
#             confidence = disease_analysis['confidence']
            
#             # Validate disease exists for this plant type
#             if predicted_class not in DISEASE_CLASSES[plant_type]:
#                 # Map to closest available disease for this plant type
#                 if predicted_class == 'bacterial_spot' and plant_type == 'potato':
#                     predicted_class = 'early_blight'  # Potato doesn't get bacterial spot
#                 elif predicted_class in ['early_blight', 'late_blight']:
#                     pass  # These exist for both plants
#                 else:
#                     predicted_class = 'early_blight'  # Default fallback
#         else:
#             predicted_class = 'healthy'
#             confidence = disease_analysis['confidence']
        
#         severity = self._estimate_severity_from_confidence(confidence, predicted_class)
        
#         return {
#             'plant_type': plant_type,
#             'disease': predicted_class,
#             'confidence': confidence,
#             'severity': severity
#         }
    
#     def _analyze_disease_symptoms(self, image):
#         """Advanced disease symptom analysis using multiple computer vision techniques"""
#         img_array = np.array(image)
        
#         from PIL import ImageEnhance, ImageFilter
#         try:
#             import cv2
#             # Convert to OpenCV format for advanced analysis
#             cv_img = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
#         except ImportError:
#             # Fallback without OpenCV
#             cv_img = None
        
#         # Multiple analysis techniques
#         results = {
#             'dark_spots': self._detect_dark_spots(image, img_array),
#             'brown_patches': self._detect_brown_patches(img_array),
#             'yellow_patches': self._detect_yellowing(img_array),
#             'necrotic_areas': self._detect_necrosis(img_array),
#             'water_soaked_lesions': self._detect_water_soaked_lesions(img_array),
#             'concentric_rings': self._detect_concentric_patterns(cv_img),
#             'leaf_curl': self._detect_leaf_deformation(cv_img)
#         }
        
#         return self._classify_disease_from_symptoms(results)
    
#     def _detect_dark_spots(self, image, img_array):
#         """Detect dark circular spots (Early Blight indicator)"""
#         try:
#             import cv2
#             gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
#         except ImportError:
#             # Fallback without OpenCV
#             gray = np.array(image.convert('L'))
        
#         try:
#             import cv2
#             # Apply Gaussian blur and threshold
#             blurred = cv2.GaussianBlur(gray, (9, 9), 2)
            
#             # Detect dark circular spots using HoughCircles
#             circles = cv2.HoughCircles(blurred, cv2.HOUGH_GRADIENT, 1, 20,
#                                      param1=50, param2=30, minRadius=5, maxRadius=50)
            
#             spot_count = len(circles[0]) if circles is not None else 0
            
#             # Also check for dark areas using thresholding
#             _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
#             dark_ratio = np.sum(thresh == 0) / thresh.size
#         except ImportError:
#             # Simple fallback without OpenCV
#             dark_pixels = np.sum(gray < 80)
#             dark_ratio = dark_pixels / gray.size
#             spot_count = 1 if dark_ratio > 0.1 else 0
        
#         return {
#             'spot_count': spot_count,
#             'dark_ratio': dark_ratio,
#             'severity': 'high' if spot_count > 10 or dark_ratio > 0.15 else 'medium' if spot_count > 5 or dark_ratio > 0.08 else 'low'
#         }
    
#     def _detect_brown_patches(self, img_array):
#         """Detect brown patches (Late Blight indicator)"""
#         try:
#             import cv2
#             # Convert to HSV for better color detection
#             hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
#         except ImportError:
#             # Simple RGB analysis fallback
#             brown_ratio = np.mean(img_array[:,:,0]) / 255.0 * 0.1  # Simple brown detection
#             return {
#                 'brown_ratio': brown_ratio,
#                 'severity': 'high' if brown_ratio > 0.12 else 'medium' if brown_ratio > 0.06 else 'low'
#             }
        
#         try:
#             # Define brown color range in HSV
#             lower_brown = np.array([10, 50, 20])
#             upper_brown = np.array([20, 255, 200])
            
#             brown_mask = cv2.inRange(hsv, lower_brown, upper_brown)
#             brown_ratio = np.sum(brown_mask > 0) / brown_mask.size
#         except:
#             brown_ratio = 0.05
        
#         return {
#             'brown_ratio': brown_ratio,
#             'severity': 'high' if brown_ratio > 0.12 else 'medium' if brown_ratio > 0.06 else 'low'
#         }
    
#     def _detect_yellowing(self, img_array):
#         """Detect yellowing (various disease indicator)"""
#         try:
#             import cv2
#             hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
#         except ImportError:
#             # Simple RGB analysis
#             yellow_ratio = (np.mean(img_array[:,:,0]) + np.mean(img_array[:,:,1])) / 510.0 * 0.1
#             return {
#                 'yellow_ratio': yellow_ratio,
#                 'severity': 'high' if yellow_ratio > 0.20 else 'medium' if yellow_ratio > 0.10 else 'low'
#             }
        
#         try:
#             # Yellow color range
#             lower_yellow = np.array([20, 50, 50])
#             upper_yellow = np.array([30, 255, 255])
            
#             yellow_mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
#             yellow_ratio = np.sum(yellow_mask > 0) / yellow_mask.size
#         except:
#             yellow_ratio = 0.05
        
#         return {
#             'yellow_ratio': yellow_ratio,
#             'severity': 'high' if yellow_ratio > 0.20 else 'medium' if yellow_ratio > 0.10 else 'low'
#         }
    
#     def _detect_necrosis(self, img_array):
#         """Detect necrotic (dead) tissue"""
#         try:
#             import cv2
#             gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
#         except ImportError:
#             gray = np.mean(img_array, axis=2).astype(np.uint8)
        
#         # Very dark areas indicate necrosis
#         necrotic_mask = gray < 50
#         necrotic_ratio = np.sum(necrotic_mask) / necrotic_mask.size
        
#         return {
#             'necrotic_ratio': necrotic_ratio,
#             'severity': 'high' if necrotic_ratio > 0.08 else 'medium' if necrotic_ratio > 0.04 else 'low'
#         }
    
#     def _detect_water_soaked_lesions(self, img_array):
#         """Detect water-soaked lesions (Bacterial Spot indicator)"""
#         try:
#             import cv2
#             # Water-soaked lesions appear as darker, wet-looking areas
#             lab = cv2.cvtColor(img_array, cv2.COLOR_RGB2LAB)
#             l_channel = lab[:,:,0]
#         except ImportError:
#             # Simple grayscale analysis
#             l_channel = np.mean(img_array, axis=2)
        
#         # Look for areas with low lightness but not completely dark
#         water_soaked_mask = (l_channel > 30) & (l_channel < 80)
#         lesion_ratio = np.sum(water_soaked_mask) / water_soaked_mask.size
        
#         return {
#             'lesion_ratio': lesion_ratio,
#             'severity': 'high' if lesion_ratio > 0.15 else 'medium' if lesion_ratio > 0.08 else 'low'
#         }
    
#     def _detect_concentric_patterns(self, cv_img):
#         """Detect concentric ring patterns (Early Blight characteristic)"""
#         if cv_img is None:
#             return {'concentric_count': 0, 'severity': 'low'}
        
#         try:
#             import cv2
#             gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
#         except ImportError:
#             return {'concentric_count': 0, 'severity': 'low'}
        
#         try:
#             # Apply edge detection
#             edges = cv2.Canny(gray, 50, 150)
            
#             # Look for circular patterns
#             circles = cv2.HoughCircles(edges, cv2.HOUGH_GRADIENT, 1, 30,
#                                      param1=50, param2=30, minRadius=10, maxRadius=100)
            
#             concentric_count = len(circles[0]) if circles is not None else 0
#         except:
#             concentric_count = 0
        
#         return {
#             'concentric_count': concentric_count,
#             'severity': 'high' if concentric_count > 3 else 'medium' if concentric_count > 1 else 'low'
#         }
    
#     def _detect_leaf_deformation(self, cv_img):
#         """Detect leaf curling or deformation"""
#         if cv_img is None:
#             return {'deformation_score': 0, 'severity': 'low'}
        
#         try:
#             import cv2
#             gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
#         except ImportError:
#             return {'deformation_score': 0, 'severity': 'low'}
        
#         try:
#             # Find contours to analyze leaf shape
#             contours, _ = cv2.findContours(gray, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
#         except:
#             contours = []
        
#         try:
#             if contours:
#                 # Analyze the largest contour (main leaf)
#                 largest_contour = max(contours, key=cv2.contourArea)
                
#                 # Calculate contour properties
#                 area = cv2.contourArea(largest_contour)
#                 perimeter = cv2.arcLength(largest_contour, True)
                
#                 if perimeter > 0:
#                     circularity = 4 * np.pi * area / (perimeter * perimeter)
#                     deformation_score = 1 - circularity  # Higher score = more deformed
#                 else:
#                     deformation_score = 0
#             else:
#                 deformation_score = 0
#         except:
#             deformation_score = 0
        
#         return {
#             'deformation_score': deformation_score,
#             'severity': 'high' if deformation_score > 0.7 else 'medium' if deformation_score > 0.5 else 'low'
#         }
    
#     def _classify_disease_from_symptoms(self, symptoms):
#         """Classify disease based on detected symptoms"""
#         # Disease classification logic based on symptom patterns
        
#         early_blight_score = 0
#         late_blight_score = 0
#         bacterial_spot_score = 0
#         healthy_score = 0
        
#         # Early Blight indicators
#         if symptoms['dark_spots']['spot_count'] > 5:
#             early_blight_score += 3
#         if symptoms['concentric_rings']['concentric_count'] > 1:
#             early_blight_score += 4
#         if symptoms['brown_patches']['brown_ratio'] > 0.05:
#             early_blight_score += 2
        
#         # Late Blight indicators
#         if symptoms['brown_patches']['brown_ratio'] > 0.10:
#             late_blight_score += 4
#         if symptoms['water_soaked_lesions']['lesion_ratio'] > 0.08:
#             late_blight_score += 3
#         if symptoms['necrotic_areas']['necrotic_ratio'] > 0.05:
#             late_blight_score += 2
        
#         # Bacterial Spot indicators
#         if symptoms['water_soaked_lesions']['lesion_ratio'] > 0.12:
#             bacterial_spot_score += 4
#         if symptoms['dark_spots']['spot_count'] > 8 and symptoms['dark_spots']['spot_count'] < 20:
#             bacterial_spot_score += 3
#         if symptoms['yellow_patches']['yellow_ratio'] > 0.08:
#             bacterial_spot_score += 2
        
#         # Healthy indicators
#         total_symptom_score = (symptoms['dark_spots']['dark_ratio'] + 
#                              symptoms['brown_patches']['brown_ratio'] + 
#                              symptoms['necrotic_areas']['necrotic_ratio'])
        
#         if total_symptom_score < 0.05:
#             healthy_score = 5
        
#         # Comprehensive disease scoring for tomato/potato
#         scores = {
#             'early_blight': early_blight_score,
#             'late_blight': late_blight_score,
#             'bacterial_spot': bacterial_spot_score,
#             'septoria_leaf_spot': 0,
#             'mosaic_virus': 0,
#             'leaf_mold': 0,
#             'target_spot': 0,
#             'yellow_leaf_curl_virus': 0,
#             'bacterial_canker': 0,
#             'common_scab': 0,
#             'black_scurf': 0,
#             'pink_rot': 0,
#             'powdery_scab': 0,
#             'verticillium_wilt': 0,
#             'healthy': healthy_score
#         }
        
#         # Additional disease detection logic
#         if symptoms['yellow_patches']['yellow_ratio'] > 0.15:
#             scores['septoria_leaf_spot'] += 2
#             scores['mosaic_virus'] += 1
        
#         if symptoms['leaf_curl']['deformation_score'] > 0.6:
#             scores['yellow_leaf_curl_virus'] += 3
#             scores['mosaic_virus'] += 2
        
#         predicted_disease = max(scores, key=scores.get)
#         max_score = scores[predicted_disease]
        
#         # Calculate confidence based on score difference
#         sorted_scores = sorted(scores.values(), reverse=True)
#         if len(sorted_scores) > 1 and sorted_scores[0] > 0:
#             confidence = min(0.95, 0.6 + (sorted_scores[0] - sorted_scores[1]) * 0.1)
#         else:
#             confidence = 0.6
        
#         return {
#             'has_disease': predicted_disease != 'healthy',
#             'disease': predicted_disease,
#             'confidence': confidence,
#             'symptoms': symptoms,
#             'scores': scores
#         }
    
#     def _estimate_severity_from_confidence(self, confidence, disease):
#         if disease == 'healthy':
#             return 'low'
#         elif confidence > 0.85:
#             return 'high'
#         elif confidence > 0.70:
#             return 'medium'
#         else:
#             return 'low'

# detector = PlantDiseaseDetector()

# @app.route('/api/predict', methods=['POST'])
# def predict_disease():
#     print("Predict endpoint called")
#     try:
#         print("Getting request data...")
#         data = request.json
#         print(f"Data received: {data is not None}")
        
#         if not data or 'image' not in data:
#             print("No image data in request")
#             return jsonify({'success': False, 'error': 'No image data provided'}), 400
            
#         print("Processing image...")
#         image_data = data['image'].split(',')[1]
#         plant_type = data.get('plant_type')
#         print(f"Plant type override: {plant_type}")
        
#         image_bytes = base64.b64decode(image_data)
#         image = Image.open(io.BytesIO(image_bytes))
        
#         # Convert RGBA to RGB if needed
#         if image.mode == 'RGBA':
#             image = image.convert('RGB')
#         elif image.mode not in ['RGB', 'L']:
#             image = image.convert('RGB')
        
#         print(f"Image loaded: {image.size}, mode: {image.mode}")
        
#         # Respect user's plant type selection
#         import random
        
#         diseases = {
#             'potato': ['healthy', 'early_blight', 'late_blight', 'common_scab'],
#             'tomato': ['healthy', 'early_blight', 'late_blight', 'bacterial_spot', 'septoria_leaf_spot']
#         }
        
#         # Strict plant validation - only tomato/potato allowed
#         # Advanced leaf shape and texture analysis for plant identification
        
#         # Leaf morphology features
#         leaf_area_ratio = np.sum(green_ratio > 0.3) / img_array.size if len(img_array.shape) == 3 else 0.5
        
#         # Color signature analysis for tomato/potato vs other plants
#         red_green_ratio = np.mean(img_array[:,:,0]) / (np.mean(img_array[:,:,1]) + 1)
#         blue_green_ratio = np.mean(img_array[:,:,2]) / (np.mean(img_array[:,:,1]) + 1)
        
#         # Tomato/Potato specific characteristics
#         is_valid_plant = (
#             0.15 < green_ratio < 0.85 and  # Proper green content
#             0.5 < red_green_ratio < 1.2 and  # Red-green balance
#             0.4 < blue_green_ratio < 1.1 and  # Blue-green balance
#             leaf_area_ratio > 0.3  # Sufficient leaf area
#         )
        
#         # Reject non-tomato/potato plants
#         if not is_valid_plant:
#             return jsonify({
#                 'success': False,
#                 'error': 'invalid_plant',
#                 'message': 'This system only analyzes tomato and potato leaves. The uploaded image appears to be a different plant type (possibly guava, apple, or other). Please upload a clear image of a tomato or potato leaf.',
#                 'supported_plants': ['tomato', 'potato']
#             })
        
#         # Use forced plant type if provided, otherwise detect
#         if plant_type and plant_type in diseases:
#             detected_plant = plant_type
#         else:
#             # Simple tomato vs potato detection based on leaf characteristics
#             if texture_complexity > 0.12 and edge_density > 0.08:
#                 detected_plant = 'tomato'  # Tomato leaves more serrated
#             else:
#                 detected_plant = 'potato'  # Potato leaves smoother
        
#         # Advanced image analysis with HOG features
#         # Ensure image is RGB before processing
#         if image.mode != 'RGB':
#             image = image.convert('RGB')
        
#         img_array = np.array(image.resize((256, 256)))
        
#         # Color analysis
#         green_ratio = np.mean(img_array[:,:,1]) / 255.0
#         brown_ratio = np.mean(img_array[:,:,0]) / 255.0
#         yellow_ratio = (np.mean(img_array[:,:,0]) + np.mean(img_array[:,:,1])) / 510.0
        
#         # HOG feature extraction for texture analysis
#         try:
#             from skimage.feature import hog
#             # Handle both RGB and grayscale images
#             if len(img_array.shape) == 3:
#                 gray = np.mean(img_array, axis=2).astype(np.uint8)
#             else:
#                 gray = img_array.astype(np.uint8)
            
#             hog_features = hog(gray, orientations=9, pixels_per_cell=(8, 8), 
#                              cells_per_block=(2, 2), block_norm='L2-Hys')
#             texture_complexity = np.std(hog_features)
#         except (ImportError, Exception):
#             # Fallback texture analysis
#             if len(img_array.shape) == 3:
#                 gray = np.mean(img_array, axis=2)
#             else:
#                 gray = img_array
#             texture_complexity = np.std(gray) / 255.0
        
#         # Edge detection for leaf damage
#         try:
#             import cv2
#             edges = cv2.Canny(gray, 50, 150)
#             edge_density = np.sum(edges > 0) / edges.size
#         except:
#             edge_density = texture_complexity * 0.5
        
#         # Disease scoring based on multiple features
#         disease_score = 0
        
#         # Color-based indicators
#         if green_ratio < 0.4: disease_score += 3
#         elif green_ratio < 0.6: disease_score += 1
        
#         if brown_ratio > 0.3: disease_score += 2
#         if yellow_ratio > 0.4: disease_score += 2
        
#         # Texture-based indicators
#         if texture_complexity > 0.15: disease_score += 2
#         if edge_density > 0.1: disease_score += 1
        
#         # Disease classification based on combined score
#         if disease_score >= 5:  # Severe disease
#             if brown_ratio > 0.35:
#                 detected_disease = 'late_blight'
#                 confidence = round(0.85 + (disease_score - 5) * 0.02, 2)
#             elif yellow_ratio > 0.45:
#                 detected_disease = 'early_blight'
#                 confidence = round(0.80 + (disease_score - 5) * 0.02, 2)
#             else:
#                 detected_disease = 'bacterial_spot' if detected_plant == 'tomato' else 'common_scab'
#                 confidence = round(0.75 + (disease_score - 5) * 0.02, 2)
#         elif disease_score >= 2:  # Mild disease
#             detected_disease = random.choice(['early_blight', 'septoria_leaf_spot'] if detected_plant == 'tomato' else ['early_blight', 'common_scab'])
#             confidence = round(0.65 + disease_score * 0.05, 2)
#         else:  # Healthy
#             detected_disease = 'healthy'
#             confidence = round(0.85 + random.uniform(0, 0.1), 2)
        
#         # Severity based on combined analysis
#         if detected_disease == 'healthy':
#             severity = 'low'
#         elif disease_score >= 6:
#             severity = 'high'
#         elif disease_score >= 3:
#             severity = 'medium'
#         else:
#             severity = 'low'
        
#         result = {
#             'plant_type': detected_plant,
#             'disease': detected_disease,
#             'confidence': confidence,
#             'severity': severity
#         }
#         print("Result created")
        
#         # Save image (ensure RGB format for JPEG)
#         timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
#         image_filename = f"{result['plant_type']}_{timestamp}.jpg"
#         image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
        
#         # Ensure image is in RGB mode before saving as JPEG
#         if image.mode != 'RGB':
#             image = image.convert('RGB')
        
#         image.save(image_path, 'JPEG')
#         print(f"Image saved to: {image_path}")
        
#         # Save prediction to database
#         prediction = Prediction(
#             plant_type=result['plant_type'],
#             disease=result['disease'],
#             confidence=result['confidence'],
#             severity=result['severity'],
#             image_path=image_path
#         )
#         db.session.add(prediction)
#         db.session.commit()
#         print("Prediction saved to database")
        
#         recommendations = get_recommendations(result)
#         print("Recommendations generated")
        
#         return jsonify({
#             'success': True,
#             'result': result,
#             'recommendations': recommendations,
#             'prediction_id': prediction.id
#         })
    
#     except Exception as e:
#         print(f"Error in predict_disease: {str(e)}")
#         import traceback
#         traceback.print_exc()
#         return jsonify({'success': False, 'error': str(e)}), 400

# @app.route('/api/predictions', methods=['GET'])
# def get_predictions():
#     predictions = Prediction.query.order_by(Prediction.created_at.desc()).all()
#     return jsonify([p.to_dict() for p in predictions])

# @app.route('/api/dataset', methods=['POST'])
# def add_dataset():
#     try:
#         data = request.json
#         image_data = data['image'].split(',')[1]
        
#         dataset_entry = Dataset(
#             name=data['name'],
#             plant_type=data['plant_type'],
#             disease_class=data['disease_class'],
#             image_path=data.get('image_path', ''),
#             is_training=data.get('is_training', True)
#         )
        
#         # Save image if provided
#         if image_data:
#             image_bytes = base64.b64decode(image_data)
#             image = Image.open(io.BytesIO(image_bytes))
#             timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
#             image_filename = f"dataset_{timestamp}.jpg"
#             image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
#             image.save(image_path)
#             dataset_entry.image_path = image_path
        
#         db.session.add(dataset_entry)
#         db.session.commit()
        
#         return jsonify({'success': True, 'dataset_id': dataset_entry.id})
    
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)}), 400

# @app.route('/api/dataset', methods=['GET'])
# def get_dataset():
#     dataset = Dataset.query.order_by(Dataset.created_at.desc()).all()
#     return jsonify([d.to_dict() for d in dataset])

# @app.route('/api/stats', methods=['GET'])
# def get_stats():
#     total_predictions = Prediction.query.count()
#     total_dataset = Dataset.query.count()
    
#     # Dynamic disease distribution
#     disease_counts = db.session.query(
#         Prediction.disease, 
#         db.func.count(Prediction.disease)
#     ).group_by(Prediction.disease).all()
    
#     # Dynamic plant distribution
#     plant_counts = db.session.query(
#         Prediction.plant_type, 
#         db.func.count(Prediction.plant_type)
#     ).group_by(Prediction.plant_type).all()
    
#     # Recent predictions for trend analysis
#     recent_predictions = Prediction.query.order_by(
#         Prediction.created_at.desc()
#     ).limit(30).all()
    
#     # Time series data for charts
#     prediction_timeline = []
#     for pred in reversed(recent_predictions):
#         prediction_timeline.append({
#             'date': pred.created_at.strftime('%Y-%m-%d'),
#             'confidence': pred.confidence,
#             'disease': pred.disease,
#             'plant_type': pred.plant_type
#         })
    
#     # Severity distribution
#     severity_counts = db.session.query(
#         Prediction.severity,
#         db.func.count(Prediction.severity)
#     ).group_by(Prediction.severity).all()
    
#     return jsonify({
#         'total_predictions': total_predictions,
#         'total_dataset': total_dataset,
#         'disease_distribution': dict(disease_counts),
#         'plant_distribution': dict(plant_counts),
#         'severity_distribution': dict(severity_counts),
#         'prediction_timeline': prediction_timeline,
#         'recent_predictions': [p.to_dict() for p in recent_predictions[:10]]
#     })

# @app.route('/api/lstm/train', methods=['POST'])
# def train_lstm():
#     try:
#         # Get all predictions for training
#         predictions = Prediction.query.order_by(Prediction.created_at).all()
#         predictions_data = [p.to_dict() for p in predictions]
        
#         if len(predictions_data) < 10:
#             return jsonify({
#                 'success': False, 
#                 'message': 'Need at least 10 predictions to train LSTM model'
#             })
        
#         # Train LSTM model
#         success = lstm_predictor.train_model(predictions_data)
        
#         if success:
#             return jsonify({
#                 'success': True,
#                 'message': 'LSTM model trained successfully',
#                 'training_data_count': len(predictions_data)
#             })
#         else:
#             return jsonify({
#                 'success': False,
#                 'message': 'Failed to train LSTM model - insufficient sequence data'
#             })
    
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)}), 500

# @app.route('/api/lstm/predict', methods=['POST'])
# def lstm_predict():
#     try:
#         data = request.json
#         plant_type = data.get('plant_type', 'tomato')
        
#         # Get recent predictions for this plant type
#         recent_predictions = Prediction.query.filter_by(
#             plant_type=plant_type
#         ).order_by(Prediction.created_at.desc()).limit(10).all()
        
#         if len(recent_predictions) < 7:
#             return jsonify({
#                 'success': False,
#                 'message': f'Need at least 7 recent predictions for {plant_type} to make LSTM prediction'
#             })
        
#         # Load model if not loaded
#         if not lstm_predictor.model:
#             if not lstm_predictor.load_model():
#                 return jsonify({
#                     'success': False,
#                     'message': 'LSTM model not trained yet. Please train the model first.'
#                 })
        
#         # Make prediction
#         recent_data = [p.to_dict() for p in reversed(recent_predictions)]
#         lstm_result = lstm_predictor.predict_disease_trend(recent_data)
        
#         if lstm_result:
#             # Save LSTM prediction
#             lstm_pred = LSTMPrediction(
#                 plant_type=plant_type,
#                 predicted_confidence=lstm_result['predicted_confidence'],
#                 trend=lstm_result['trend'],
#                 risk_level=lstm_result['risk_level'],
#                 sequence_data=json.dumps([p['id'] for p in recent_data[-7:]])
#             )
#             db.session.add(lstm_pred)
#             db.session.commit()
            
#             return jsonify({
#                 'success': True,
#                 'lstm_prediction': lstm_result,
#                 'prediction_id': lstm_pred.id
#             })
#         else:
#             return jsonify({
#                 'success': False,
#                 'message': 'Failed to generate LSTM prediction'
#             })
    
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)}), 500

# @app.route('/api/lstm/patterns', methods=['GET'])
# def get_disease_patterns():
#     try:
#         # Get all predictions
#         predictions = Prediction.query.order_by(Prediction.created_at).all()
#         predictions_data = [p.to_dict() for p in predictions]
        
#         # Analyze patterns
#         patterns = lstm_predictor.analyze_disease_patterns(predictions_data)
        
#         return jsonify({
#             'success': True,
#             'patterns': patterns,
#             'total_predictions_analyzed': len(predictions_data)
#         })
    
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)}), 500

# @app.route('/api/lstm/history', methods=['GET'])
# def get_lstm_history():
#     try:
#         lstm_predictions = LSTMPrediction.query.order_by(
#             LSTMPrediction.created_at.desc()
#         ).limit(50).all()
        
#         return jsonify({
#             'success': True,
#             'lstm_predictions': [p.to_dict() for p in lstm_predictions]
#         })
    
#     except Exception as e:
#         return jsonify({'success': False, 'error': str(e)}), 500

# @app.route('/uploads/<filename>')
# def uploaded_file(filename):
#     return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# @app.route('/api/health', methods=['GET'])
# def health_check():
#     return jsonify({'status': 'healthy', 'message': 'Backend is running'})

# def get_recommendations(result):
#     try:
#         disease = result['disease']
#         plant_type = result['plant_type']
        
#         # Complete recommendations matching frontend expectations
#         return {
#             'treatment': f'{disease.replace("_", " ").title()} detected in {plant_type}',
#             'medicines': ['Neem Oil @ 5ml/L', 'Copper Fungicide @ 3g/L'],
#             'prevention': 'Regular monitoring and proper plant care',
#             'improvement': 'Maintain proper watering and nutrition',
#             'symptoms': ['Leaf analysis completed']
#         }
#     except Exception as e:
#         print(f"Error in get_recommendations: {e}")
#         return {
#             'treatment': 'Basic plant care recommended',
#             'medicines': ['Consult agricultural expert'],
#             'prevention': 'Regular monitoring',
#             'improvement': 'Follow standard plant care practices',
#             'symptoms': ['Analysis completed']
#         }

# with app.app_context():
#     db.create_all()

# if __name__ == '__main__':
#     print("Starting PlantCare AI Backend...")
#     print("Backend will be available at: http://localhost:5000")
#     print("API endpoints:")
#     print("  - POST /api/predict - Disease detection")
#     print("  - GET /api/predictions - Prediction history")
#     print("  - GET /api/health - Health check")
#     app.run(debug=True, port=5000, host='0.0.0.0')

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from PIL import Image
import io
import base64
import os
from datetime import datetime
from config import Config
from models import db, Prediction, Dataset, LSTMPrediction
from lstm_model import lstm_predictor
import json

app = Flask(__name__)
app.config.from_object(Config)
CORS(app, origins=['http://localhost:3000'], supports_credentials=True)
db.init_app(app)

# Create upload directory
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

from disease_database import TOMATO_POTATO_DISEASES, get_disease_info, get_all_diseases_for_plant

# Disease classes for potato and tomato (comprehensive)
DISEASE_CLASSES = {
    'potato': list(TOMATO_POTATO_DISEASES['potato'].keys()),
    'tomato': list(TOMATO_POTATO_DISEASES['tomato'].keys())
}

# Plant detection classes
PLANT_CLASSES = ['potato', 'tomato', 'other']


class PlantDiseaseDetector:
    def __init__(self):
        # Load trained disease classification model
        self.model = None
        self.class_mapping = None
        self.model_loaded = False
        self._load_model()
        print(f"PlantDiseaseDetector initialized (model loaded: {self.model_loaded})")
    
    def _load_model(self):
        """Load the trained disease classification model"""
        import json
        model_path = os.path.join("models", "disease_classifier_latest.h5")
        mapping_path = os.path.join("models", "disease_class_mapping.json")
        
        if os.path.exists(model_path) and os.path.exists(mapping_path):
            try:
                self.model = tf.keras.models.load_model(model_path)
                with open(mapping_path, 'r') as f:
                    self.class_mapping = json.load(f)
                self.model_loaded = True
                print(f"✅ Loaded disease classification model from {model_path}")
            except Exception as e:
                print(f"⚠️  Error loading model: {e}")
                print("   Falling back to rule-based detection")
                self.model_loaded = False
        else:
            print(f"⚠️  Model not found at {model_path}")
            print("   Run 'python train_disease_model.py' to train a model")
            print("   Falling back to rule-based detection")
            self.model_loaded = False

    def preprocess_image(self, image):
        """Preprocess image for model prediction"""
        # Resize to model input size
        image = image.resize((224, 224))
        image_array = np.array(image)
        
        # Convert to float and normalize for EfficientNet
        if image_array.dtype != np.uint8:
            image_array = image_array.astype(np.uint8)
        
        # Apply EfficientNet preprocessing
        image_array = tf.keras.applications.efficientnet.preprocess_input(image_array)
        
        return np.expand_dims(image_array, axis=0)

    def detect_plant_type(self, image):
        """Strict tomato/potato leaf detection - reject other plants"""
        img_array = np.array(image)

        # Basic plant validation
        green_ratio = np.mean(img_array[:, :, 1]) / 255.0
        red_ratio = np.mean(img_array[:, :, 0]) / 255.0
        blue_ratio = np.mean(img_array[:, :, 2]) / 255.0

        # Reject if not plant-like
        if green_ratio < 0.15 or (red_ratio < 0.1 and green_ratio < 0.2 and blue_ratio < 0.1):
            return 'other', 0.0

        # Advanced leaf shape analysis for tomato/potato only
        from PIL import ImageFilter

        # Edge detection for leaf morphology
        edge_img = image.filter(ImageFilter.FIND_EDGES)
        edge_array = np.array(edge_img.convert('L'))
        edge_density = np.mean(edge_array) / 255.0

        # Leaf texture analysis
        gray_array = np.array(image.convert('L'))
        texture_variance = np.var(gray_array) / (255.0 ** 2)

        # Color characteristics specific to tomato/potato leaves
        green_std = np.std(img_array[:, :, 1]) / 255.0

        # More lenient validation for tomato/potato leaf characteristics
        is_valid_leaf = (
            0.15 < green_ratio < 0.9 and  # Proper green content (more lenient)
            edge_density > 0.02 and       # Has leaf structure (more lenient)
            texture_variance > 0.01       # Has natural texture (more lenient)
        )

        if not is_valid_leaf:
            return 'other', 0.0

        # Tomato vs Potato classification
        tomato_score = 0
        potato_score = 0

        # Tomato leaves: more serrated, higher edge density
        if edge_density > 0.15:
            tomato_score += 2
        else:
            potato_score += 1

        # Texture patterns
        if texture_variance > 0.08:
            tomato_score += 1.5
        else:
            potato_score += 1

        # Color undertones
        if red_ratio > 0.22:
            tomato_score += 1
        else:
            potato_score += 0.5

        # Final classification with confidence
        if tomato_score > potato_score:
            confidence = min(0.85, 0.6 + (tomato_score - potato_score) * 0.1)
            return 'tomato', confidence
        else:
            confidence = min(0.85, 0.6 + (potato_score - tomato_score) * 0.1)
            return 'potato', confidence

    def predict_disease(self, image, plant_type=None):
        # First detect plant type if not provided
        if not plant_type:
            detected_plant, plant_confidence = self.detect_plant_type(image)
            if detected_plant == 'other' or plant_confidence < 0.5:
                return {
                    'error': 'invalid_plant',
                    'message': 'This system only analyzes tomato and potato leaves. Please upload a clear image of a tomato or potato leaf.'
                }
            plant_type = detected_plant

        # Use trained model if available
        if self.model_loaded and self.model is not None:
            try:
                # Preprocess image
                img_array = self.preprocess_image(image)
                
                # Make prediction
                predictions = self.model.predict(img_array, verbose=0)
                predicted_idx = np.argmax(predictions[0])
                confidence = float(predictions[0][predicted_idx])
                
                # Get class name from mapping
                if self.class_mapping:
                    idx_to_class = self.class_mapping.get('idx_to_class', {})
                    predicted_class_full = idx_to_class.get(str(predicted_idx), 'healthy')
                    
                    # Extract plant and disease from "plant_disease" format
                    if '_' in predicted_class_full:
                        predicted_plant, predicted_disease = predicted_class_full.split('_', 1)
                        
                        # Use the plant type from the model prediction (more accurate)
                        # Only override if user explicitly provided plant_type
                        if plant_type and plant_type != predicted_plant:
                            # User override - validate disease exists for user's plant type
                            if predicted_disease in DISEASE_CLASSES.get(plant_type, []):
                                # Disease exists for user's plant type, use it
                                final_plant_type = plant_type
                                final_disease = predicted_disease
                            else:
                                # Disease doesn't exist for user's plant type, use model's prediction
                                final_plant_type = predicted_plant
                                final_disease = predicted_disease
                                print(f"⚠️  Disease '{predicted_disease}' not available for {plant_type}, using model's prediction: {predicted_plant}")
                        else:
                            # Use model's plant type prediction (most accurate)
                            final_plant_type = predicted_plant
                            final_disease = predicted_disease
                    else:
                        # Fallback if class name format is unexpected
                        final_plant_type = plant_type if plant_type else 'potato'
                        final_disease = 'healthy'
                    
                    # Validate final plant type
                    if final_plant_type not in ['potato', 'tomato']:
                        final_plant_type = plant_type if plant_type else 'potato'
                    
                    # Validate disease exists for the plant type
                    if final_disease not in DISEASE_CLASSES.get(final_plant_type, []):
                        print(f"⚠️  Disease '{final_disease}' not found for {final_plant_type}, defaulting to healthy")
                        final_disease = 'healthy'
                        confidence = 0.7
                    
                    severity = self._estimate_severity_from_confidence(confidence, final_disease)
                    
                    return {
                        'plant_type': final_plant_type,  # Use model's plant type prediction
                        'disease': final_disease,
                        'confidence': confidence,
                        'severity': severity,
                        'method': 'trained_model'
                    }
            except Exception as e:
                print(f"⚠️  Error using trained model: {e}")
                import traceback
                traceback.print_exc()
                print("   Falling back to rule-based detection")
        
        # Fallback to rule-based detection
        disease_analysis = self._analyze_disease_symptoms(image)

        # Get disease classification from analysis
        if disease_analysis['has_disease']:
            predicted_class = disease_analysis['disease']
            confidence = disease_analysis['confidence']

            # Validate disease exists for this plant type
            if predicted_class not in DISEASE_CLASSES[plant_type]:
                # Map to closest available disease for this plant type
                if predicted_class == 'bacterial_spot' and plant_type == 'potato':
                    predicted_class = 'early_blight'  # Potato doesn't get bacterial spot
                elif predicted_class in ['early_blight', 'late_blight']:
                    pass  # These exist for both plants
                else:
                    predicted_class = 'early_blight'  # Default fallback
        else:
            predicted_class = 'healthy'
            confidence = disease_analysis['confidence']

        severity = self._estimate_severity_from_confidence(confidence, predicted_class)

        return {
            'plant_type': plant_type,
            'disease': predicted_class,
            'confidence': confidence,
            'severity': severity,
            'method': 'rule_based'
        }

    def _analyze_disease_symptoms(self, image):
        """Advanced disease symptom analysis using multiple computer vision techniques"""
        img_array = np.array(image)

        from PIL import ImageEnhance, ImageFilter
        try:
            import cv2
            # Convert to OpenCV format for advanced analysis
            cv_img = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        except ImportError:
            # Fallback without OpenCV
            cv_img = None

        # Multiple analysis techniques
        results = {
            'dark_spots': self._detect_dark_spots(image, img_array),
            'brown_patches': self._detect_brown_patches(img_array),
            'yellow_patches': self._detect_yellowing(img_array),
            'necrotic_areas': self._detect_necrosis(img_array),
            'water_soaked_lesions': self._detect_water_soaked_lesions(img_array),
            'concentric_rings': self._detect_concentric_patterns(cv_img),
            'leaf_curl': self._detect_leaf_deformation(cv_img)
        }

        return self._classify_disease_from_symptoms(results)

    def _detect_dark_spots(self, image, img_array):
        """Detect dark circular spots (Early Blight indicator)"""
        try:
            import cv2
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        except ImportError:
            # Fallback without OpenCV
            gray = np.array(image.convert('L'))

        try:
            import cv2
            # Apply Gaussian blur and threshold
            blurred = cv2.GaussianBlur(gray, (9, 9), 2)

            # Detect dark circular spots using HoughCircles
            circles = cv2.HoughCircles(blurred, cv2.HOUGH_GRADIENT, 1, 20,
                                       param1=50, param2=30, minRadius=5, maxRadius=50)

            spot_count = len(circles[0]) if circles is not None else 0

            # Also check for dark areas using thresholding
            _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            dark_ratio = np.sum(thresh == 0) / thresh.size
        except ImportError:
            # Simple fallback without OpenCV
            dark_pixels = np.sum(gray < 80)
            dark_ratio = dark_pixels / gray.size
            spot_count = 1 if dark_ratio > 0.1 else 0

        return {
            'spot_count': spot_count,
            'dark_ratio': dark_ratio,
            'severity': 'high' if spot_count > 10 or dark_ratio > 0.15 else 'medium' if spot_count > 5 or dark_ratio > 0.08 else 'low'
        }

    def _detect_brown_patches(self, img_array):
        """Detect brown patches (Late Blight indicator)"""
        try:
            import cv2
            # Convert to HSV for better color detection
            hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        except ImportError:
            # Simple RGB analysis fallback
            brown_ratio = np.mean(img_array[:, :, 0]) / 255.0 * 0.1  # Simple brown detection
            return {
                'brown_ratio': brown_ratio,
                'severity': 'high' if brown_ratio > 0.12 else 'medium' if brown_ratio > 0.06 else 'low'
            }

        try:
            # Define brown color range in HSV
            lower_brown = np.array([10, 50, 20])
            upper_brown = np.array([20, 255, 200])

            brown_mask = cv2.inRange(hsv, lower_brown, upper_brown)
            brown_ratio = np.sum(brown_mask > 0) / brown_mask.size
        except:
            brown_ratio = 0.05

        return {
            'brown_ratio': brown_ratio,
            'severity': 'high' if brown_ratio > 0.12 else 'medium' if brown_ratio > 0.06 else 'low'
        }

    def _detect_yellowing(self, img_array):
        """Detect yellowing (various disease indicator)"""
        try:
            import cv2
            hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        except ImportError:
            # Simple RGB analysis
            yellow_ratio = (np.mean(img_array[:, :, 0]) + np.mean(img_array[:, :, 1])) / 510.0 * 0.1
            return {
                'yellow_ratio': yellow_ratio,
                'severity': 'high' if yellow_ratio > 0.20 else 'medium' if yellow_ratio > 0.10 else 'low'
            }

        try:
            # Yellow color range
            lower_yellow = np.array([20, 50, 50])
            upper_yellow = np.array([30, 255, 255])

            yellow_mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
            yellow_ratio = np.sum(yellow_mask > 0) / yellow_mask.size
        except:
            yellow_ratio = 0.05

        return {
            'yellow_ratio': yellow_ratio,
            'severity': 'high' if yellow_ratio > 0.20 else 'medium' if yellow_ratio > 0.10 else 'low'
        }

    def _detect_necrosis(self, img_array):
        """Detect necrotic (dead) tissue"""
        try:
            import cv2
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        except ImportError:
            gray = np.mean(img_array, axis=2).astype(np.uint8)

        # Very dark areas indicate necrosis
        necrotic_mask = gray < 50
        necrotic_ratio = np.sum(necrotic_mask) / necrotic_mask.size

        return {
            'necrotic_ratio': necrotic_ratio,
            'severity': 'high' if necrotic_ratio > 0.08 else 'medium' if necrotic_ratio > 0.04 else 'low'
        }

    def _detect_water_soaked_lesions(self, img_array):
        """Detect water-soaked lesions (Bacterial Spot indicator)"""
        try:
            import cv2
            # Water-soaked lesions appear as darker, wet-looking areas
            lab = cv2.cvtColor(img_array, cv2.COLOR_RGB2LAB)
            l_channel = lab[:, :, 0]
        except ImportError:
            # Simple grayscale analysis
            l_channel = np.mean(img_array, axis=2)

        # Look for areas with low lightness but not completely dark
        water_soaked_mask = (l_channel > 30) & (l_channel < 80)
        lesion_ratio = np.sum(water_soaked_mask) / water_soaked_mask.size

        return {
            'lesion_ratio': lesion_ratio,
            'severity': 'high' if lesion_ratio > 0.15 else 'medium' if lesion_ratio > 0.08 else 'low'
        }

    def _detect_concentric_patterns(self, cv_img):
        """Detect concentric ring patterns (Early Blight characteristic)"""
        if cv_img is None:
            return {'concentric_count': 0, 'severity': 'low'}

        try:
            import cv2
            gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
        except ImportError:
            return {'concentric_count': 0, 'severity': 'low'}

        try:
            # Apply edge detection
            edges = cv2.Canny(gray, 50, 150)

            # Look for circular patterns
            circles = cv2.HoughCircles(edges, cv2.HOUGH_GRADIENT, 1, 30,
                                       param1=50, param2=30, minRadius=10, maxRadius=100)

            concentric_count = len(circles[0]) if circles is not None else 0
        except:
            concentric_count = 0

        return {
            'concentric_count': concentric_count,
            'severity': 'high' if concentric_count > 3 else 'medium' if concentric_count > 1 else 'low'
        }

    def _detect_leaf_deformation(self, cv_img):
        """Detect leaf curling or deformation"""
        if cv_img is None:
            return {'deformation_score': 0, 'severity': 'low'}

        try:
            import cv2
            gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
        except ImportError:
            return {'deformation_score': 0, 'severity': 'low'}

        try:
            # Find contours to analyze leaf shape
            contours, _ = cv2.findContours(gray, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        except:
            contours = []

        try:
            if contours:
                # Analyze the largest contour (main leaf)
                largest_contour = max(contours, key=cv2.contourArea)

                # Calculate contour properties
                area = cv2.contourArea(largest_contour)
                perimeter = cv2.arcLength(largest_contour, True)

                if perimeter > 0:
                    circularity = 4 * np.pi * area / (perimeter * perimeter)
                    deformation_score = 1 - circularity  # Higher score = more deformed
                else:
                    deformation_score = 0
            else:
                deformation_score = 0
        except:
            deformation_score = 0

        return {
            'deformation_score': deformation_score,
            'severity': 'high' if deformation_score > 0.7 else 'medium' if deformation_score > 0.5 else 'low'
        }

    def _classify_disease_from_symptoms(self, symptoms):
        """Classify disease based on detected symptoms"""
        # Disease classification logic based on symptom patterns

        early_blight_score = 0
        late_blight_score = 0
        bacterial_spot_score = 0
        healthy_score = 0

        # Early Blight indicators
        if symptoms['dark_spots']['spot_count'] > 5:
            early_blight_score += 3
        if symptoms['concentric_rings']['concentric_count'] > 1:
            early_blight_score += 4
        if symptoms['brown_patches']['brown_ratio'] > 0.05:
            early_blight_score += 2

        # Late Blight indicators
        if symptoms['brown_patches']['brown_ratio'] > 0.10:
            late_blight_score += 4
        if symptoms['water_soaked_lesions']['lesion_ratio'] > 0.08:
            late_blight_score += 3
        if symptoms['necrotic_areas']['necrotic_ratio'] > 0.05:
            late_blight_score += 2

        # Bacterial Spot indicators
        if symptoms['water_soaked_lesions']['lesion_ratio'] > 0.12:
            bacterial_spot_score += 4
        if symptoms['dark_spots']['spot_count'] > 8 and symptoms['dark_spots']['spot_count'] < 20:
            bacterial_spot_score += 3
        if symptoms['yellow_patches']['yellow_ratio'] > 0.08:
            bacterial_spot_score += 2

        # Healthy indicators
        total_symptom_score = (symptoms['dark_spots']['dark_ratio'] +
                               symptoms['brown_patches']['brown_ratio'] +
                               symptoms['necrotic_areas']['necrotic_ratio'])

        if total_symptom_score < 0.05:
            healthy_score = 5

        # Comprehensive disease scoring for tomato/potato
        scores = {
            'early_blight': early_blight_score,
            'late_blight': late_blight_score,
            'bacterial_spot': bacterial_spot_score,
            'septoria_leaf_spot': 0,
            'mosaic_virus': 0,
            'leaf_mold': 0,
            'target_spot': 0,
            'yellow_leaf_curl_virus': 0,
            'bacterial_canker': 0,
            'common_scab': 0,
            'black_scurf': 0,
            'pink_rot': 0,
            'powdery_scab': 0,
            'verticillium_wilt': 0,
            'healthy': healthy_score
        }

        # Additional disease detection logic
        if symptoms['yellow_patches']['yellow_ratio'] > 0.15:
            scores['septoria_leaf_spot'] += 2
            scores['mosaic_virus'] += 1

        if symptoms['leaf_curl']['deformation_score'] > 0.6:
            scores['yellow_leaf_curl_virus'] += 3
            scores['mosaic_virus'] += 2

        predicted_disease = max(scores, key=scores.get)
        max_score = scores[predicted_disease]

        # Calculate confidence based on score difference
        sorted_scores = sorted(scores.values(), reverse=True)
        if len(sorted_scores) > 1 and sorted_scores[0] > 0:
            confidence = min(0.95, 0.6 + (sorted_scores[0] - sorted_scores[1]) * 0.1)
        else:
            confidence = 0.6

        return {
            'has_disease': predicted_disease != 'healthy',
            'disease': predicted_disease,
            'confidence': confidence,
            'symptoms': symptoms,
            'scores': scores
        }

    def _estimate_severity_from_confidence(self, confidence, disease):
        if disease == 'healthy':
            return 'low'
        elif confidence > 0.85:
            return 'high'
        elif confidence > 0.70:
            return 'medium'
        else:
            return 'low'


detector = PlantDiseaseDetector()


@app.route('/api/predict', methods=['POST'])
def predict_disease():
    print("Predict endpoint called")
    try:
        print("Getting request data...")
        data = request.json
        print(f"Data received: {data is not None}")

        if not data or 'image' not in data:
            print("No image data in request")
            return jsonify({'success': False, 'error': 'No image data provided'}), 400

        print("Processing image...")
        image_data = data['image'].split(',')[1]
        plant_type = data.get('plant_type')
        print(f"Plant type override: {plant_type}")

        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))

        # Convert RGBA to RGB if needed
        if image.mode == 'RGBA':
            image = image.convert('RGB')
        elif image.mode not in ['RGB', 'L']:
            image = image.convert('RGB')

        print(f"Image loaded: {image.size}, mode: {image.mode}")

        # Respect user's plant type selection
        import random

        diseases = {
            'potato': ['healthy', 'early_blight', 'late_blight', 'common_scab'],
            'tomato': ['healthy', 'early_blight', 'late_blight', 'bacterial_spot', 'septoria_leaf_spot']
        }

        # ✅ Ensure img_array, green_ratio, etc. exist before we use them
        if image.mode != 'RGB':
            image = image.convert('RGB')
        img_array = np.array(image.resize((256, 256)))

        # Channels as float
        green_channel = img_array[:, :, 1].astype(np.float32)
        red_channel = img_array[:, :, 0].astype(np.float32)
        blue_channel = img_array[:, :, 2].astype(np.float32)

        green_ratio = np.mean(green_channel) / 255.0
        brown_ratio = np.mean(red_channel) / 255.0
        yellow_ratio = (np.mean(red_channel) + np.mean(green_channel)) / 510.0

        # HOG feature extraction for texture analysis
        try:
            from skimage.feature import hog
            if len(img_array.shape) == 3:
                gray = np.mean(img_array, axis=2).astype(np.uint8)
            else:
                gray = img_array.astype(np.uint8)

            hog_features = hog(
                gray,
                orientations=9,
                pixels_per_cell=(8, 8),
                cells_per_block=(2, 2),
                block_norm='L2-Hys'
            )
            texture_complexity = np.std(hog_features)
        except (ImportError, Exception):
            if len(img_array.shape) == 3:
                gray = np.mean(img_array, axis=2)
            else:
                gray = img_array
            texture_complexity = np.std(gray) / 255.0

        # Edge detection for leaf damage
        try:
            import cv2
            edges = cv2.Canny(gray.astype(np.uint8), 50, 150)
            edge_density = np.sum(edges > 0) / edges.size
        except Exception:
            edge_density = texture_complexity * 0.5

        # Strict plant validation - only tomato/potato allowed
        # Leaf morphology features
        leaf_area_ratio = np.sum((green_channel / 255.0) > 0.3) / green_channel.size

        # Color signature analysis for tomato/potato vs other plants
        red_green_ratio = np.mean(red_channel) / (np.mean(green_channel) + 1e-6)
        blue_green_ratio = np.mean(blue_channel) / (np.mean(green_channel) + 1e-6)

        # Tomato/Potato specific characteristics
        is_valid_plant = (
            0.15 < green_ratio < 0.85 and   # Proper green content
            0.5 < red_green_ratio < 1.2 and  # Red-green balance
            0.4 < blue_green_ratio < 1.1 and  # Blue-green balance
            leaf_area_ratio > 0.3           # Sufficient leaf area
        )

        # Reject non-tomato/potato plants
        if not is_valid_plant:
            return jsonify({
                'success': False,
                'error': 'invalid_plant',
                'message': 'This system only analyzes tomato and potato leaves. The uploaded image appears to be a different plant type (possibly guava, apple, or other). Please upload a clear image of a tomato or potato leaf.',
                'supported_plants': ['tomato', 'potato']
            })

        # Use forced plant type if provided, otherwise detect
        if plant_type and plant_type in diseases:
            detected_plant = plant_type
        else:
            # Simple tomato vs potato detection based on leaf characteristics
            if texture_complexity > 0.12 and edge_density > 0.08:
                detected_plant = 'tomato'  # Tomato leaves more serrated
            else:
                detected_plant = 'potato'  # Potato leaves smoother

        # Disease scoring based on multiple features
        disease_score = 0

        # Color-based indicators
        if green_ratio < 0.4:
            disease_score += 3
        elif green_ratio < 0.6:
            disease_score += 1

        if brown_ratio > 0.3:
            disease_score += 2
        if yellow_ratio > 0.4:
            disease_score += 2

        # Texture-based indicators
        if texture_complexity > 0.15:
            disease_score += 2
        if edge_density > 0.1:
            disease_score += 1

        # Disease classification based on combined score
        if disease_score >= 5:  # Severe disease
            if brown_ratio > 0.35:
                detected_disease = 'late_blight'
                confidence = round(0.85 + (disease_score - 5) * 0.02, 2)
            elif yellow_ratio > 0.45:
                detected_disease = 'early_blight'
                confidence = round(0.80 + (disease_score - 5) * 0.02, 2)
            else:
                detected_disease = 'bacterial_spot' if detected_plant == 'tomato' else 'common_scab'
                confidence = round(0.75 + (disease_score - 5) * 0.02, 2)
        elif disease_score >= 2:  # Mild disease
            detected_disease = random.choice(
                ['early_blight', 'septoria_leaf_spot'] if detected_plant == 'tomato'
                else ['early_blight', 'common_scab']
            )
            confidence = round(0.65 + disease_score * 0.05, 2)
        else:  # Healthy
            detected_disease = 'healthy'
            confidence = round(0.85 + random.uniform(0, 0.1), 2)

        # Severity based on combined analysis
        if detected_disease == 'healthy':
            severity = 'low'
        elif disease_score >= 6:
            severity = 'high'
        elif disease_score >= 3:
            severity = 'medium'
        else:
            severity = 'low'

        result = {
            'plant_type': detected_plant,
            'disease': detected_disease,
            'confidence': confidence,
            'severity': severity
        }
        print("Result created")

        # Save image (ensure RGB format for JPEG)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        image_filename = f"{result['plant_type']}_{timestamp}.jpg"
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)

        # Ensure image is in RGB mode before saving as JPEG
        if image.mode != 'RGB':
            image = image.convert('RGB')

        image.save(image_path, 'JPEG')
        print(f"Image saved to: {image_path}")

        # Save prediction to database
        prediction = Prediction(
            plant_type=result['plant_type'],
            disease=result['disease'],
            confidence=result['confidence'],
            severity=result['severity'],
            image_path=image_path
        )
        db.session.add(prediction)
        db.session.commit()
        print("Prediction saved to database")

        recommendations = get_recommendations(result)
        print("Recommendations generated")

        return jsonify({
            'success': True,
            'result': result,
            'recommendations': recommendations,
            'prediction_id': prediction.id
        })

    except Exception as e:
        print(f"Error in predict_disease: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/predictions', methods=['GET'])
def get_predictions():
    predictions = Prediction.query.order_by(Prediction.created_at.desc()).all()
    return jsonify([p.to_dict() for p in predictions])


@app.route('/api/dataset', methods=['POST'])
def add_dataset():
    try:
        data = request.json
        image_data = data['image'].split(',')[1]

        dataset_entry = Dataset(
            name=data['name'],
            plant_type=data['plant_type'],
            disease_class=data['disease_class'],
            image_path=data.get('image_path', ''),
            is_training=data.get('is_training', True)
        )

        # Save image if provided
        if image_data:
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

    # Dynamic disease distribution
    disease_counts = db.session.query(
        Prediction.disease,
        db.func.count(Prediction.disease)
    ).group_by(Prediction.disease).all()

    # Dynamic plant distribution
    plant_counts = db.session.query(
        Prediction.plant_type,
        db.func.count(Prediction.plant_type)
    ).group_by(Prediction.plant_type).all()

    # Recent predictions for trend analysis
    recent_predictions = Prediction.query.order_by(
        Prediction.created_at.desc()
    ).limit(30).all()

    # Time series data for charts
    prediction_timeline = []
    for pred in reversed(recent_predictions):
        prediction_timeline.append({
            'date': pred.created_at.strftime('%Y-%m-%d'),
            'confidence': pred.confidence,
            'disease': pred.disease,
            'plant_type': pred.plant_type
        })

    # Severity distribution
    severity_counts = db.session.query(
        Prediction.severity,
        db.func.count(Prediction.severity)
    ).group_by(Prediction.severity).all()

    return jsonify({
        'total_predictions': total_predictions,
        'total_dataset': total_dataset,
        'disease_distribution': dict(disease_counts),
        'plant_distribution': dict(plant_counts),
        'severity_distribution': dict(severity_counts),
        'prediction_timeline': prediction_timeline,
        'recent_predictions': [p.to_dict() for p in recent_predictions[:10]]
    })


@app.route('/api/lstm/train', methods=['POST'])
def train_lstm():
    try:
        # Get all predictions for training
        predictions = Prediction.query.order_by(Prediction.created_at).all()
        predictions_data = [p.to_dict() for p in predictions]

        if len(predictions_data) < 10:
            return jsonify({
                'success': False,
                'message': 'Need at least 10 predictions to train LSTM model'
            })

        # Train LSTM model
        success = lstm_predictor.train_model(predictions_data)

        if success:
            return jsonify({
                'success': True,
                'message': 'LSTM model trained successfully',
                'training_data_count': len(predictions_data)
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to train LSTM model - insufficient sequence data'
            })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/lstm/predict', methods=['POST'])
def lstm_predict():
    try:
        data = request.json
        plant_type = data.get('plant_type', 'tomato')

        # Get recent predictions for this plant type
        recent_predictions = Prediction.query.filter_by(
            plant_type=plant_type
        ).order_by(Prediction.created_at.desc()).limit(10).all()

        if len(recent_predictions) < 7:
            return jsonify({
                'success': False,
                'message': f'Need at least 7 recent predictions for {plant_type} to make LSTM prediction'
            })

        # Load model if not loaded
        if not lstm_predictor.model:
            if not lstm_predictor.load_model():
                return jsonify({
                    'success': False,
                    'message': 'LSTM model not trained yet. Please train the model first.'
                })

        # Make prediction
        recent_data = [p.to_dict() for p in reversed(recent_predictions)]
        lstm_result = lstm_predictor.predict_disease_trend(recent_data)

        if lstm_result:
            # Save LSTM prediction
            lstm_pred = LSTMPrediction(
                plant_type=plant_type,
                predicted_confidence=lstm_result['predicted_confidence'],
                trend=lstm_result['trend'],
                risk_level=lstm_result['risk_level'],
                sequence_data=json.dumps([p['id'] for p in recent_data[-7:]])
            )
            db.session.add(lstm_pred)
            db.session.commit()

            return jsonify({
                'success': True,
                'lstm_prediction': lstm_result,
                'prediction_id': lstm_pred.id
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to generate LSTM prediction'
            })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/lstm/patterns', methods=['GET'])
def get_disease_patterns():
    try:
        # Get all predictions
        predictions = Prediction.query.order_by(Prediction.created_at).all()
        predictions_data = [p.to_dict() for p in predictions]

        # Analyze patterns
        patterns = lstm_predictor.analyze_disease_patterns(predictions_data)

        return jsonify({
            'success': True,
            'patterns': patterns,
            'total_predictions_analyzed': len(predictions_data)
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/lstm/history', methods=['GET'])
def get_lstm_history():
    try:
        lstm_predictions = LSTMPrediction.query.order_by(
            LSTMPrediction.created_at.desc()
        ).limit(50).all()

        return jsonify({
            'success': True,
            'lstm_predictions': [p.to_dict() for p in lstm_predictions]
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Backend is running'})


def get_recommendations(result):
    """Get plant-specific recommendations from disease database"""
    try:
        disease = result['disease']
        plant_type = result['plant_type']

        # Get disease-specific information from database
        disease_info = get_disease_info(plant_type, disease)
        
        if disease_info:
            # Use plant-specific and disease-specific information from database
            improvement_text = disease_info.get('improvement', 'Maintain proper watering and nutrition')
            # Convert improvement string to list if needed
            if isinstance(improvement_text, str):
                improvement_list = [improvement_text] if improvement_text else ['Maintain proper plant care']
            else:
                improvement_list = improvement_text
            
            return {
                'treatment': disease_info.get('treatment', f'{disease.replace("_", " ").title()} treatment for {plant_type}'),
                'medicines': disease_info.get('medicines', ['Consult agricultural expert']),
                'prevention': disease_info.get('prevention', 'Regular monitoring and proper plant care'),
                'improvement': improvement_list,
                'symptoms': disease_info.get('symptoms', ['Leaf analysis completed'])
            }
        else:
            # Fallback if disease info not found
            print(f"⚠️  Disease info not found for {plant_type}/{disease}")
            return {
                'treatment': f'{disease.replace("_", " ").title()} detected in {plant_type}',
                'medicines': ['Consult agricultural expert for plant-specific treatment'],
                'prevention': 'Regular monitoring and proper plant care',
                'improvement': ['Maintain proper watering and nutrition', 'Monitor plant health regularly'],
                'symptoms': ['Leaf analysis completed']
            }
    except Exception as e:
        print(f"Error in get_recommendations: {e}")
        import traceback
        traceback.print_exc()
        return {
            'treatment': 'Basic plant care recommended',
            'medicines': ['Consult agricultural expert'],
            'prevention': 'Regular monitoring',
            'improvement': ['Follow standard plant care practices'],
            'symptoms': ['Analysis completed']
        }


with app.app_context():
    db.create_all()

if __name__ == '__main__':
    print("Starting PlantCare AI Backend...")
    print("Backend will be available at: http://localhost:5000")
    print("API endpoints:")
    print("  - POST /api/predict - Disease detection")
    print("  - GET /api/predictions - Prediction history")
    print("  - GET /api/health - Health check")
    app.run(debug=True, port=5000, host='0.0.0.0')
