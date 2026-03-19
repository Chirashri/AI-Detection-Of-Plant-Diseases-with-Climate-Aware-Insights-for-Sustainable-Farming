from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class LSTMPrediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    plant_type = db.Column(db.String(50), nullable=False)
    predicted_confidence = db.Column(db.Float, nullable=False)
    trend = db.Column(db.String(20), nullable=False)
    risk_level = db.Column(db.String(20), nullable=False)
    sequence_data = db.Column(db.Text)  # JSON string of input sequence
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'plant_type': self.plant_type,
            'predicted_confidence': self.predicted_confidence,
            'trend': self.trend,
            'risk_level': self.risk_level,
            'sequence_data': self.sequence_data,
            'created_at': self.created_at.isoformat()
        }

class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    plant_type = db.Column(db.String(50), nullable=False)
    disease = db.Column(db.String(100), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    image_path = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'plant_type': self.plant_type,
            'disease': self.disease,
            'confidence': self.confidence,
            'severity': self.severity,
            'image_path': self.image_path,
            'created_at': self.created_at.isoformat()
        }

class Dataset(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    plant_type = db.Column(db.String(50), nullable=False)
    disease_class = db.Column(db.String(100), nullable=False)
    image_path = db.Column(db.String(200), nullable=False)
    is_training = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'plant_type': self.plant_type,
            'disease_class': self.disease_class,
            'image_path': self.image_path,
            'is_training': self.is_training,
            'created_at': self.created_at.isoformat()
        }