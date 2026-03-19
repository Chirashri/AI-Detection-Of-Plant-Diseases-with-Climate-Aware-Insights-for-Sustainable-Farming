# Training Status

## Current Training Configuration

✅ **Training is now running in the background**

### Training Parameters:
- **Maximum Epochs**: 100 (initial training)
- **Fine-tuning Epochs**: Up to 100 additional epochs
- **Early Stopping Patience**: 50 epochs (very lenient)
- **Batch Size**: 16
- **Target Accuracy**: 85%+
- **Estimated Time**: 2-3 hours

### Training Strategy:
1. **Phase 1 - Initial Training**:
   - Freeze EfficientNet base model
   - Train classifier head (1024 → 512 → num_classes)
   - Uses class weights for imbalanced data
   - Up to 100 epochs with early stopping

2. **Phase 2 - Fine-tuning**:
   - Unfreeze last 50 layers of EfficientNet
   - Very low learning rate (0.00005)
   - Up to 100 additional epochs
   - Continues until 85%+ accuracy or early stopping

### Model Architecture:
- **Base**: EfficientNetB0 (pre-trained on ImageNet)
- **Pooling**: GlobalAveragePooling + GlobalMaxPooling (concatenated)
- **Dense Layers**: 1024 → 512 → num_classes
- **Regularization**: Dropout (0.4, 0.4, 0.3) + Batch Normalization

### Data Augmentation:
- Random rotations (0-360°)
- Random flips (horizontal & vertical)
- Color augmentation (brightness, contrast, saturation)
- Random cropping (90% crop then resize)

## Monitor Training

### Quick Check:
```bash
python check_training.py
```

### Detailed Monitoring:
```powershell
.\monitor_training.ps1
```

### Check Process:
```powershell
Get-Process python | Where-Object {$_.Path -like "*venv*"}
```

## Expected Output Files

When training completes, you'll find:
- `models/disease_classifier_YYYYMMDD-HHMMSS.h5` - Timestamped best model
- `models/disease_classifier_latest.h5` - Latest trained model (auto-updated)
- `models/disease_class_mapping.json` - Class name mappings

## Training Progress

The model will:
1. ✅ Load and preprocess images
2. ✅ Build model architecture
3. ✅ Train initial phase (up to 100 epochs)
4. ✅ Fine-tune for better accuracy (up to 100 epochs)
5. ✅ Save best model automatically
6. ✅ Generate class mapping file

## What to Expect

- **Training time**: 2-3 hours (depending on hardware)
- **Final accuracy**: Should reach 85%+ on validation set
- **Model size**: ~50-60 MB
- **Automatic saving**: Best model saved when validation accuracy improves

## After Training

The Flask app will automatically load the new model from:
`models/disease_classifier_latest.h5`

No restart needed - the model is loaded on app startup!





