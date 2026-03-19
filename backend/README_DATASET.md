# Dataset Setup Guide for Potato and Tomato Leaf Disease Detection

This guide explains how to set up the dataset for training the disease classification model.

## Dataset Structure

The dataset should be organized in the following structure:

```
dataset/
├── potato/
│   ├── healthy/
│   │   ├── image1.jpg
│   │   ├── image2.jpg
│   │   └── ...
│   ├── early_blight/
│   │   ├── image1.jpg
│   │   └── ...
│   ├── late_blight/
│   ├── common_scab/
│   ├── black_scurf/
│   ├── pink_rot/
│   ├── powdery_scab/
│   └── verticillium_wilt/
└── tomato/
    ├── healthy/
    ├── early_blight/
    ├── late_blight/
    ├── bacterial_spot/
    ├── septoria_leaf_spot/
    ├── mosaic_virus/
    ├── leaf_mold/
    ├── target_spot/
    ├── yellow_leaf_curl_virus/
    └── bacterial_canker/
```

## Quick Start

1. **Create the dataset structure:**
   ```bash
   cd backend
   python prepare_dataset.py create
   ```

2. **Add your images:**
   - Download or collect images for each disease class
   - Place them in the corresponding directories
   - Recommended: At least 50-100 images per class for good results

3. **Check dataset information:**
   ```bash
   python prepare_dataset.py info
   ```

4. **Train the model:**
   ```bash
   python train_disease_model.py --epochs 30
   ```

## Dataset Sources

### Recommended Public Datasets:

1. **PlantVillage Dataset**
   - Kaggle: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
   - Contains potato and tomato leaf images with diseases
   - Large dataset with good quality images

2. **Plant Pathology 2020**
   - Kaggle: https://www.kaggle.com/c/plant-pathology-2020-fgvc7
   - Focused on apple leaves but may have relevant images

3. **Create Your Own Dataset**
   - Take photos of potato and tomato leaves
   - Label them according to disease type
   - Ensure good lighting and clear images

## Organizing Existing Images

If you have images with naming patterns like `potato_healthy_001.jpg`, you can organize them:

```bash
python prepare_dataset.py organize <source_directory>
```

## Training Options

### Basic Training:
```bash
python train_disease_model.py
```

### Advanced Training:
```bash
# More epochs for better accuracy
python train_disease_model.py --epochs 50 --batch_size 32

# With fine-tuning
python train_disease_model.py --epochs 30 --fine_tune
```

### Training Parameters:
- `--dataset_dir`: Path to dataset directory (default: `dataset`)
- `--epochs`: Number of training epochs (default: 30)
- `--batch_size`: Batch size (default: 32)
- `--fine_tune`: Enable fine-tuning after initial training

## Model Output

After training, the model will be saved to:
- `models/disease_classifier_latest.h5` - Latest trained model
- `models/disease_class_mapping.json` - Class name mappings

The model will automatically be loaded by the Flask app when making predictions.

## Tips for Better Results

1. **Image Quality:**
   - Use clear, well-lit images
   - Avoid blurry or dark images
   - Ensure the leaf is the main focus

2. **Dataset Size:**
   - Minimum: 50 images per class
   - Recommended: 100+ images per class
   - More images = better accuracy

3. **Class Balance:**
   - Try to have similar number of images for each disease class
   - If unbalanced, the model may be biased toward majority classes

4. **Data Augmentation:**
   - The training script automatically applies augmentation
   - This helps the model generalize better

## Troubleshooting

### "Not enough images" error:
- Add more images to your dataset
- Ensure images are in correct directories
- Check file extensions (.jpg, .jpeg, .png)

### "Model not found" warning:
- Train the model first using `train_disease_model.py`
- Check that model files are in the `models/` directory

### Low accuracy:
- Add more training images
- Increase number of epochs
- Use fine-tuning option
- Check image quality

## Next Steps

After training:
1. The model will be automatically used by the Flask app
2. Test predictions using the `/api/predict` endpoint
3. Monitor accuracy and retrain if needed





