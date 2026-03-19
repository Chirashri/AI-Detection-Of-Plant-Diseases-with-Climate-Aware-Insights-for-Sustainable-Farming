# Backend Training & Evaluation

This document explains how to train and evaluate the plant type classifier locally.

Prerequisites
- Python 3.10+ (3.11 recommended)
- Install dependencies from `requirements.txt` (TensorFlow included):

```powershell
cd .\plant\backend
python -m pip install -r requirements.txt
```

Training
- Train EfficientNet-B0 (feature extractor):

```powershell
python .\train_plant_type_model.py --model efficientnet --epochs 10 --batch_size 16
```

- Fine-tune last N layers (after initial training):

```powershell
python .\train_plant_type_model.py --model efficientnet --epochs 15 --batch_size 8 --fine_tune_layers 20
```

- Train a small CNN baseline:

```powershell
python .\train_plant_type_model.py --model cnn --epochs 12 --batch_size 16
```

Evaluation
- Run the evaluation script to print classification report and save a confusion matrix image:

```powershell
python .\evaluate_model.py --model_path .\models\plant_type_efficientnet_b0_20250101-000000.h5 --uploads .\uploads --out_dir .\models
```

Grad-CAM
- Use `gradcam.py` utilities to generate heatmaps for individual images. Example usage (Python interactive):

```python
from tensorflow.keras.models import load_model
from gradcam import make_gradcam_heatmap, save_and_overlay_heatmap
import numpy as np
import cv2

model = load_model('models/your_model.h5')
img = cv2.imread('uploads/tomato_1.jpg')
img_resized = cv2.resize(img, (224, 224))
img_rgb = cv2.cvtColor(img_resized, cv2.COLOR_BGR2RGB)
img_array = np.expand_dims(img_rgb.astype('float32'), axis=0)
heatmap = make_gradcam_heatmap(img_array, model)
save_and_overlay_heatmap('uploads/tomato_1.jpg', heatmap, 'gradcam_tomato_1.png')
```

Notes
- The training script labels images by filename: `potato_*.jpg` and `tomato_*.jpg`.
- For reliable results aim for hundreds of images per class and varied backgrounds/lighting.
