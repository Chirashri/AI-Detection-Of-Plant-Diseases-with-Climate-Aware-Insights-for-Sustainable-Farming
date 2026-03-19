"""
Training script for potato and tomato leaf disease classification.
This script trains a CNN model to classify diseases in potato and tomato leaves.
"""
import os
import argparse
import datetime
import numpy as np
from pathlib import Path

# Delay TensorFlow import
try:
    import tensorflow as tf
    from tensorflow.keras import layers, models, callbacks
    from tensorflow.keras.applications import EfficientNetB0
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    TF_AVAILABLE = True
except Exception as e:
    print(f"TensorFlow import error: {e}")
    tf = None
    TF_AVAILABLE = False

from disease_database import TOMATO_POTATO_DISEASES

# Configuration
DATASET_DIR = "dataset"  # Main dataset directory
MODEL_DIR = "models"
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
DEFAULT_EPOCHS = 100
VALIDATION_SPLIT = 0.2

# Get all disease classes for each plant
POTATO_DISEASES = list(TOMATO_POTATO_DISEASES['potato'].keys())
TOMATO_DISEASES = list(TOMATO_POTATO_DISEASES['tomato'].keys())

# Combined classes: plant_type + disease
# Format: "potato_healthy", "potato_early_blight", "tomato_healthy", etc.
# Will be updated based on actual available classes in dataset
ALL_CLASSES = []
for plant in ['potato', 'tomato']:
    for disease in TOMATO_POTATO_DISEASES[plant].keys():
        ALL_CLASSES.append(f"{plant}_{disease}")

NUM_CLASSES = len(ALL_CLASSES)  # Will be updated when loading dataset
print(f"Maximum possible classes: {NUM_CLASSES}")


def check_dataset_structure(dataset_dir):
    """Check if dataset directory has the correct structure"""
    if not os.path.exists(dataset_dir):
        print(f"ERROR: Dataset directory '{dataset_dir}' not found!")
        print(f"\nExpected structure:")
        print(f"{dataset_dir}/")
        print(f"  potato/")
        for disease in POTATO_DISEASES:
            print(f"    {disease}/")
            print(f"      [images...]")
        print(f"  tomato/")
        for disease in TOMATO_DISEASES:
            print(f"    {disease}/")
            print(f"      [images...]")
        return False
    
    # Check for plant directories
    missing_plants = []
    for plant in ['potato', 'tomato']:
        plant_dir = os.path.join(dataset_dir, plant)
        if not os.path.exists(plant_dir):
            missing_plants.append(plant)
            continue
        
        # Check for disease directories
        missing_diseases = []
        for disease in TOMATO_POTATO_DISEASES[plant].keys():
            disease_dir = os.path.join(plant_dir, disease)
            if not os.path.exists(disease_dir):
                missing_diseases.append(disease)
                continue
            
            # Count images
            image_files = [f for f in os.listdir(disease_dir) 
                          if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            if len(image_files) == 0:
                print(f"Warning: {disease_dir} has no images!")
        
        if missing_diseases:
            print(f"Warning: Missing disease folders in {plant}: {missing_diseases}")
    
    if missing_plants:
        print(f"ERROR: Missing plant directories: {missing_plants}")
        return False
    
    return True


def load_dataset_from_directory(dataset_dir):
    """Load images and labels from directory structure"""
    image_paths = []
    labels = []
    # Only create mapping for classes that actually have images
    available_classes = []
    class_to_idx = {}
    idx_to_class = {}
    
    print(f"\nLoading dataset from: {dataset_dir}")
    
    for plant in ['potato', 'tomato']:
        plant_dir = os.path.join(dataset_dir, plant)
        if not os.path.exists(plant_dir):
            continue
        
        for disease in TOMATO_POTATO_DISEASES[plant].keys():
            disease_dir = os.path.join(plant_dir, disease)
            if not os.path.exists(disease_dir):
                continue
            
            class_name = f"{plant}_{disease}"
            
            # Get all image files
            image_files = [f for f in os.listdir(disease_dir) 
                          if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            
            # Only add class if it has images
            if len(image_files) > 0:
                if class_name not in class_to_idx:
                    class_idx = len(available_classes)
                    class_to_idx[class_name] = class_idx
                    idx_to_class[class_idx] = class_name
                    available_classes.append(class_name)
                
                class_idx = class_to_idx[class_name]
                
                for img_file in image_files:
                    img_path = os.path.join(disease_dir, img_file)
                    image_paths.append(img_path)
                    labels.append(class_idx)
                
                print(f"  {class_name}: {len(image_files)} images")
    
    print(f"\nTotal images: {len(image_paths)}")
    print(f"Total classes with images: {len(available_classes)}")
    print(f"Classes: {available_classes}")
    
    if len(image_paths) < 50:
        raise RuntimeError(
            f"Not enough images! Found {len(image_paths)}, need at least 50. "
            f"Please add more images to the dataset directory."
        )
    
    # Update global ALL_CLASSES to only include classes with images
    global ALL_CLASSES, NUM_CLASSES
    ALL_CLASSES = available_classes
    NUM_CLASSES = len(available_classes)
    
    return np.array(image_paths), np.array(labels), class_to_idx


def load_and_preprocess_image(path, label):
    """Load and preprocess image for training"""
    img_bytes = tf.io.read_file(path)
    img = tf.io.decode_image(img_bytes, channels=3, expand_animations=False)
    img = tf.image.resize(img, IMG_SIZE)
    img = tf.cast(img, tf.float32) / 255.0
    return img, label


def build_model(num_classes, input_shape=(224, 224, 3)):
    """Build EfficientNet-based model with STRONG focus on plant type differentiation"""
    # Use EfficientNetB0 as base - good balance of accuracy and speed
    base_model = EfficientNetB0(
        include_top=False,
        weights='imagenet',
        input_shape=input_shape
    )
    
    # Freeze base model initially
    base_model.trainable = False
    
    # Build model with STRONG focus on plant type differentiation
    inputs = tf.keras.Input(shape=input_shape)
    x = tf.keras.applications.efficientnet.preprocess_input(inputs)
    x = base_model(x, training=False)
    
    # Use both GlobalAveragePooling and GlobalMaxPooling for richer features
    gap = layers.GlobalAveragePooling2D()(x)
    gmp = layers.GlobalMaxPooling2D()(x)
    x = layers.Concatenate()([gap, gmp])
    
    # Larger network to better learn plant-specific features
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(2048, activation='relu')(x)  # Increased from 1024
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.4)(x)
    x = layers.Dense(1024, activation='relu')(x)  # Additional layer
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.4)(x)
    x = layers.Dense(512, activation='relu')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(num_classes, activation='softmax', name='disease_class')(x)
    
    model = models.Model(inputs, outputs)
    
    # Use lower initial learning rate for better convergence
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.0005),  # Reduced from 0.001
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model, base_model


def create_data_generators(image_paths, labels, batch_size=32, validation_split=0.2):
    """Create train and validation datasets with aggressive augmentation"""
    # Shuffle data
    indices = np.arange(len(image_paths))
    np.random.shuffle(indices)
    image_paths = image_paths[indices]
    labels = labels[indices]
    
    # Split train/val
    split_idx = int(len(image_paths) * (1 - validation_split))
    train_paths = image_paths[:split_idx]
    train_labels = labels[:split_idx]
    val_paths = image_paths[split_idx:]
    val_labels = labels[split_idx:]
    
    print(f"\nTrain samples: {len(train_paths)}")
    print(f"Validation samples: {len(val_paths)}")
    
    # Enhanced data augmentation function for training
    # More conservative to preserve plant type features
    def augment_image(image, label):
        # Random rotation (preserves leaf shape)
        image = tf.image.rot90(image, k=tf.random.uniform([], 0, 4, dtype=tf.int32))
        
        # Random flips (only horizontal to preserve natural orientation)
        image = tf.image.random_flip_left_right(image)
        # No vertical flip - preserves leaf orientation
        
        # Moderate brightness and contrast (preserves color differences between plants)
        image = tf.image.random_brightness(image, 0.15)  # Reduced from 0.2
        image = tf.image.random_contrast(image, 0.9, 1.1)  # Reduced from 0.8-1.2
        
        # Moderate saturation (preserves plant color characteristics)
        image = tf.image.random_saturation(image, 0.9, 1.1)  # Reduced from 0.8-1.2
        
        # Random crop and resize (preserve more of the leaf)
        image = tf.image.random_crop(image, [int(IMG_SIZE[0]*0.95), int(IMG_SIZE[1]*0.95), 3])  # 95% instead of 90%
        image = tf.image.resize(image, IMG_SIZE)
        
        return image, label
    
    # Create datasets with augmentation
    train_ds = tf.data.Dataset.from_tensor_slices((train_paths, train_labels))
    train_ds = train_ds.map(load_and_preprocess_image, num_parallel_calls=tf.data.AUTOTUNE)
    train_ds = train_ds.map(augment_image, num_parallel_calls=tf.data.AUTOTUNE)
    train_ds = train_ds.shuffle(2000).batch(batch_size).prefetch(tf.data.AUTOTUNE)
    
    val_ds = tf.data.Dataset.from_tensor_slices((val_paths, val_labels))
    val_ds = val_ds.map(load_and_preprocess_image, num_parallel_calls=tf.data.AUTOTUNE)
    val_ds = val_ds.batch(batch_size).prefetch(tf.data.AUTOTUNE)
    
    return train_ds, val_ds, train_labels


def calculate_class_weights(labels, num_classes):
    """Calculate class weights for imbalanced dataset"""
    from sklearn.utils.class_weight import compute_class_weight
    
    class_weights = compute_class_weight(
        'balanced',
        classes=np.unique(labels),
        y=labels
    )
    class_weight_dict = {i: weight for i, weight in enumerate(class_weights)}
    return class_weight_dict

def train_model(model, train_ds, val_ds, train_labels, epochs, model_dir, fine_tune=True):
    """Train the model with improved strategy"""
    os.makedirs(model_dir, exist_ok=True)
    
    # Calculate class weights for imbalanced data
    num_classes = len(np.unique(train_labels))
    class_weights = calculate_class_weights(train_labels, num_classes)
    print(f"\nClass weights: {class_weights}")
    
    # Callbacks
    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    model_name = f"disease_classifier_{timestamp}"
    model_path = os.path.join(model_dir, f"{model_name}.h5")
    
    callbacks_list = [
        callbacks.ModelCheckpoint(
            model_path,
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1,
            save_weights_only=False
        ),
        # DISABLED Early Stopping - train all epochs to completion
        # callbacks.EarlyStopping(
        #     monitor='val_accuracy',
        #     patience=200,
        #     restore_best_weights=True,
        #     verbose=1,
        #     min_delta=0.0
        # ),
        callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=15,  # More patience before reducing LR
            min_lr=1e-8,
            verbose=1,
            mode='min'
        )
    ]
    
    print(f"\n{'='*60}")
    print(f"Starting training...")
    print(f"Epochs: {epochs} (will train ALL epochs - early stopping DISABLED)")
    print(f"Target: 85%+ validation accuracy")
    print(f"Model will be saved to: {model_path}")
    print(f"{'='*60}\n")
    print("Training will run for ALL 100 epochs (early stopping DISABLED)")
    print("Using ALL available images in dataset for maximum accuracy")
    print("This ensures complete training. This may take 2-3 hours. Please be patient...\n")
    
    # Train with class weights
    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=epochs,
        callbacks=callbacks_list,
        verbose=1,
        class_weight=class_weights
    )
    
    # Fine-tuning (always do this for better accuracy)
    if fine_tune:
        print("\n" + "="*60)
        print("Starting fine-tuning phase...")
        print("Will train for ALL 100 epochs (early stopping DISABLED)")
        print("="*60)
        
        # Unfreeze more layers for fine-tuning
        # Find the EfficientNet base model in the layers
        base_model = None
        for layer in model.layers:
            if hasattr(layer, 'layers') and len(layer.layers) > 0:
                # Check if this is EfficientNet (has many layers)
                if len(layer.layers) > 100:
                    base_model = layer
                    break
        
        if base_model is None:
            print("Warning: Could not find EfficientNet base model for fine-tuning")
            print("Skipping fine-tuning phase")
            return model_path, history
        
        base_model.trainable = True
        
        # Unfreeze last 50 layers (more aggressive fine-tuning)
        for layer in base_model.layers[-50:]:
            layer.trainable = True
        
        # Recompile with lower learning rate
        model.compile(
            optimizer=tf.keras.optimizers.Adam(learning_rate=0.00005),  # Very low LR for fine-tuning
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        fine_tune_path = os.path.join(model_dir, f"{model_name}_finetuned.h5")
        callbacks_list[0].filepath = fine_tune_path
        # Fine-tuning callbacks (no early stopping)
        fine_tune_callbacks = [
            callbacks_list[0],  # ModelCheckpoint
            callbacks_list[1],  # ReduceLROnPlateau
        ]
        
        print(f"Fine-tuning with {len([l for l in base_model.layers if l.trainable])} trainable layers")
        
        fine_tune_history = model.fit(
            train_ds,
            validation_data=val_ds,
            epochs=100,  # More epochs for fine-tuning to reach 85%+
            callbacks=fine_tune_callbacks,  # Use callbacks without early stopping
            verbose=1,
            class_weight=class_weights,
            initial_epoch=len(history.history['loss'])
        )
        
        # Merge histories safely
        for key in history.history.keys():
            if key in fine_tune_history.history:
                history.history[key].extend(fine_tune_history.history[key])
        
        model_path = fine_tune_path
    
    # Save final model
    final_model_path = os.path.join(model_dir, "disease_classifier_latest.h5")
    model.save(final_model_path)
    print(f"\nSUCCESS: Final model saved to: {final_model_path}")
    
    # Save class mapping
    import json
    class_mapping_path = os.path.join(model_dir, "disease_class_mapping.json")
    with open(class_mapping_path, 'w') as f:
        json.dump({
            'classes': ALL_CLASSES,
            'class_to_idx': {cls: idx for idx, cls in enumerate(ALL_CLASSES)},
            'idx_to_class': {idx: cls for idx, cls in enumerate(ALL_CLASSES)}
        }, f, indent=2)
    print(f"SUCCESS: Class mapping saved to: {class_mapping_path}")
    
    return model_path, history


def main():
    parser = argparse.ArgumentParser(description="Train disease classification model")
    parser.add_argument("--dataset_dir", type=str, default=DATASET_DIR,
                       help="Path to dataset directory")
    parser.add_argument("--epochs", type=int, default=DEFAULT_EPOCHS,
                       help="Number of training epochs")
    parser.add_argument("--batch_size", type=int, default=BATCH_SIZE,
                       help="Batch size")
    parser.add_argument("--fine_tune", action="store_true",
                       help="Enable fine-tuning after initial training")
    args = parser.parse_args()
    
    if not TF_AVAILABLE:
        print("ERROR: TensorFlow is not available!")
        print("Install TensorFlow: pip install tensorflow")
        return
    
    # Check dataset
    if not check_dataset_structure(args.dataset_dir):
        print("\nERROR: Dataset structure is incorrect!")
        print("\nPlease organize your dataset as follows:")
        print(f"{args.dataset_dir}/")
        print("  potato/")
        print("    healthy/")
        print("    early_blight/")
        print("    late_blight/")
        print("    ...")
        print("  tomato/")
        print("    healthy/")
        print("    early_blight/")
        print("    ...")
        return
    
    # Load dataset
    try:
        image_paths, labels, class_to_idx = load_dataset_from_directory(args.dataset_dir)
    except Exception as e:
        print(f"ERROR: Error loading dataset: {e}")
        return
    
    # Create data generators
    train_ds, val_ds, train_labels = create_data_generators(
        image_paths, labels, 
        batch_size=args.batch_size,
        validation_split=VALIDATION_SPLIT
    )
    
    # Build model
    print("\nBuilding model...")
    model, base_model = build_model(NUM_CLASSES)
    model.summary()
    
    # Train with fine-tuning enabled by default for better accuracy
    model_path, history = train_model(
        model, train_ds, val_ds, train_labels,
        epochs=args.epochs,
        model_dir=MODEL_DIR,
        fine_tune=True  # Always fine-tune for better accuracy
    )
    
    # Print results
    print("\n" + "="*60)
    print("Training completed!")
    print(f"Best model: {model_path}")
    print(f"Final validation accuracy: {max(history.history['val_accuracy']):.4f}")
    print("="*60)


if __name__ == "__main__":
    main()

