# Quick Start Guide: Training Disease Detection Model

This guide will help you quickly set up and train a model for potato and tomato leaf disease detection.

## Step 1: Prepare Dataset Structure

```bash
cd backend
python prepare_dataset.py create
```

This creates the directory structure for your dataset.

## Step 2: Add Images to Dataset

You need to add images for each disease class. Here are your options:

### Option A: Use PlantVillage Dataset (Recommended)

1. **Download from Kaggle:**
   - Go to: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
   - Download the dataset
   - Extract it

2. **Organize the images:**
   - Find potato and tomato leaf images in the extracted folder
   - Copy them to the appropriate directories:
     - `dataset/potato/healthy/`
     - `dataset/potato/early_blight/`
     - `dataset/potato/late_blight/`
     - `dataset/tomato/healthy/`
     - `dataset/tomato/early_blight/`
     - etc.

### Option B: Use Your Own Images

1. Take photos of potato and tomato leaves
2. Label them according to disease type
3. Place them in the corresponding directories

### Option C: Use Existing Images

If you have images in `uploads/` directory:
```bash
python prepare_dataset.py organize uploads
```

## Step 3: Verify Dataset

Check that your dataset is properly organized:

```bash
python prepare_dataset.py info
```

You should see the number of images for each disease class. Aim for at least 50-100 images per class.

## Step 4: Train the Model

### Basic Training (Recommended for first time):
```bash
python train_disease_model.py --epochs 30
```

### Advanced Training (Better accuracy):
```bash
# More epochs
python train_disease_model.py --epochs 50 --batch_size 32

# With fine-tuning (best accuracy)
python train_disease_model.py --epochs 30 --fine_tune
```

Training will:
- Load images from the `dataset/` directory
- Split into training and validation sets
- Train an EfficientNet-based CNN model
- Save the model to `models/disease_classifier_latest.h5`

## Step 5: Test the Model

The trained model will automatically be loaded by the Flask app. To test:

1. Start the backend:
   ```bash
   python app.py
   ```

2. Make a prediction through the API or frontend
3. The model will classify the disease and show:
   - Plant type (potato/tomato)
   - Disease name
   - Confidence score
   - Severity level

## Expected Output

After training, you should see:
```
✅ Final model saved to: models/disease_classifier_latest.h5
✅ Class mapping saved to: models/disease_class_mapping.json
Final validation accuracy: 0.XXXX
```

## Troubleshooting

### "Not enough images" error
- Add more images to your dataset
- Ensure images are in correct directories
- Check file extensions (.jpg, .jpeg, .png)

### Low accuracy
- Add more training images (100+ per class recommended)
- Increase epochs: `--epochs 50`
- Use fine-tuning: `--fine_tune`
- Ensure image quality is good

### Model not loading
- Make sure training completed successfully
- Check that `models/disease_classifier_latest.h5` exists
- Check that `models/disease_class_mapping.json` exists

## Dataset Requirements

- **Minimum:** 50 images per disease class
- **Recommended:** 100+ images per disease class
- **Image format:** JPG, JPEG, or PNG
- **Image quality:** Clear, well-lit, focused on the leaf

## Supported Diseases

### Potato:
- healthy
- early_blight
- late_blight
- common_scab
- black_scurf
- pink_rot
- powdery_scab
- verticillium_wilt

### Tomato:
- healthy
- early_blight
- late_blight
- bacterial_spot
- septoria_leaf_spot
- mosaic_virus
- leaf_mold
- target_spot
- yellow_leaf_curl_virus
- bacterial_canker

## Next Steps

After training:
1. The model is automatically used by the app
2. Test with real images
3. Monitor accuracy and retrain if needed
4. Fine-tune with more data for better results





