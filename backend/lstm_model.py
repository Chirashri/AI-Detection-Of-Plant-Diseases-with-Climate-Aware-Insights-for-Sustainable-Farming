import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam
from sklearn.preprocessing import MinMaxScaler
import joblib
import os
from datetime import datetime, timedelta
from models import db, Prediction

class PlantDiseaseLSTM:
    def __init__(self):
        self.model = None
        self.scaler = MinMaxScaler()
        self.sequence_length = 7  # 7 days of data
        self.model_path = 'lstm_disease_model.h5'
        self.scaler_path = 'lstm_scaler.pkl'
        
    def prepare_sequence_data(self, predictions_data):
        """Convert prediction history to time series sequences"""
        # Group by plant_type and disease
        sequences = []
        labels = []
        
        # Create feature vectors from predictions
        features = []
        for pred in predictions_data:
            feature_vector = [
                pred['confidence'],
                1 if pred['severity'] == 'high' else 0.5 if pred['severity'] == 'medium' else 0,
                1 if pred['plant_type'] == 'tomato' else 0,
                1 if pred['disease'] == 'early_blight' else 0,
                1 if pred['disease'] == 'late_blight' else 0,
                1 if pred['disease'] == 'bacterial_spot' else 0
            ]
            features.append(feature_vector)
        
        if len(features) < self.sequence_length:
            return np.array([]), np.array([])
            
        # Create sequences
        for i in range(len(features) - self.sequence_length):
            seq = features[i:i + self.sequence_length]
            next_pred = features[i + self.sequence_length]
            sequences.append(seq)
            labels.append(next_pred[0])  # Predict confidence
            
        return np.array(sequences), np.array(labels)
    
    def build_model(self, input_shape):
        """Build LSTM model for disease prediction"""
        model = Sequential([
            LSTM(50, return_sequences=True, input_shape=input_shape),
            Dropout(0.2),
            LSTM(50, return_sequences=False),
            Dropout(0.2),
            Dense(25),
            Dense(1, activation='sigmoid')
        ])
        
        model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        return model
    
    def train_model(self, predictions_data):
        """Train LSTM model on historical predictions"""
        X, y = self.prepare_sequence_data(predictions_data)
        
        if len(X) == 0:
            return False
            
        # Scale the data
        X_scaled = self.scaler.fit_transform(X.reshape(-1, X.shape[-1])).reshape(X.shape)
        
        # Build and train model
        self.model = self.build_model((X.shape[1], X.shape[2]))
        
        # Train the model
        history = self.model.fit(
            X_scaled, y,
            epochs=50,
            batch_size=32,
            validation_split=0.2,
            verbose=0
        )
        
        # Save model and scaler
        self.model.save(self.model_path)
        joblib.dump(self.scaler, self.scaler_path)
        
        return True
    
    def load_model(self):
        """Load trained LSTM model"""
        if os.path.exists(self.model_path) and os.path.exists(self.scaler_path):
            self.model = tf.keras.models.load_model(self.model_path)
            self.scaler = joblib.load(self.scaler_path)
            return True
        return False
    
    def predict_disease_trend(self, recent_predictions):
        """Predict disease trend using LSTM"""
        if not self.model or len(recent_predictions) < self.sequence_length:
            return None
            
        # Prepare input sequence
        features = []
        for pred in recent_predictions[-self.sequence_length:]:
            feature_vector = [
                pred['confidence'],
                1 if pred['severity'] == 'high' else 0.5 if pred['severity'] == 'medium' else 0,
                1 if pred['plant_type'] == 'tomato' else 0,
                1 if pred['disease'] == 'early_blight' else 0,
                1 if pred['disease'] == 'late_blight' else 0,
                1 if pred['disease'] == 'bacterial_spot' else 0
            ]
            features.append(feature_vector)
        
        # Scale and predict
        X = np.array([features])
        X_scaled = self.scaler.transform(X.reshape(-1, X.shape[-1])).reshape(X.shape)
        
        prediction = self.model.predict(X_scaled, verbose=0)[0][0]
        
        return {
            'predicted_confidence': float(prediction),
            'trend': 'increasing' if prediction > recent_predictions[-1]['confidence'] else 'decreasing',
            'risk_level': 'high' if prediction > 0.8 else 'medium' if prediction > 0.6 else 'low'
        }
    
    def analyze_disease_patterns(self, predictions_data):
        """Analyze disease patterns using LSTM insights"""
        if len(predictions_data) < 5:
            return {'message': 'Insufficient data for pattern analysis'}
        
        # Group by disease type
        disease_patterns = {}
        for disease in ['early_blight', 'late_blight', 'bacterial_spot', 'healthy']:
            disease_preds = [p for p in predictions_data if p['disease'] == disease]
            if len(disease_preds) >= 3:
                confidences = [p['confidence'] for p in disease_preds]
                disease_patterns[disease] = {
                    'frequency': len(disease_preds),
                    'avg_confidence': np.mean(confidences),
                    'trend': 'stable' if np.std(confidences) < 0.1 else 'variable'
                }
        
        return disease_patterns

# Global LSTM instance
lstm_predictor = PlantDiseaseLSTM()