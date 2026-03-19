"""
Organize existing images from uploads/ directory using database predictions.
This script reads predictions from the database and organizes images into the dataset structure.
"""
import os
import shutil
import sqlite3
from pathlib import Path

UPLOADS_DIR = "uploads"
DATASET_DIR = "dataset"

def organize_images_from_database():
    """Organize images from uploads/ using database predictions"""
    # Find database file
    db_paths = [
        "instance/plant_disease.db",
        "plant_disease.db",
        os.path.join("instance", "plant_disease.db")
    ]
    
    db_path = None
    for path in db_paths:
        if os.path.exists(path):
            db_path = path
            break
    
    if not db_path:
        print("⚠️  Database not found!")
        print("   Images will be organized by plant type only (as 'healthy')")
        return organize_by_plant_type_only()
    
    # Connect to database
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Get all predictions with image paths
        cursor.execute("""
            SELECT plant_type, disease, image_path 
            FROM prediction 
            WHERE image_path IS NOT NULL
        """)
        predictions = cursor.fetchall()
        
        print(f"Found {len(predictions)} predictions in database")
        
        if len(predictions) == 0:
            print("⚠️  No predictions found in database!")
            print("   Images will be organized by plant type only (as 'healthy')")
            conn.close()
            return organize_by_plant_type_only()
        
        conn.close()
    except Exception as e:
        print(f"⚠️  Error reading database: {e}")
        print("   Images will be organized by plant type only (as 'healthy')")
        return organize_by_plant_type_only()
    
    # Create dataset structure
    os.makedirs(DATASET_DIR, exist_ok=True)
    
    organized = 0
    skipped = 0
    errors = 0
    
    for plant_type, disease, image_path in predictions:
        try:
            # Handle both full paths and relative paths
            if os.path.isabs(image_path):
                source_path = image_path
            else:
                # Try relative to uploads
                filename = os.path.basename(image_path)
                source_path = os.path.join(UPLOADS_DIR, filename)
            
            if not os.path.exists(source_path):
                # Try just the filename in uploads
                filename = os.path.basename(image_path)
                if os.path.exists(os.path.join(UPLOADS_DIR, filename)):
                    source_path = os.path.join(UPLOADS_DIR, filename)
                else:
                    skipped += 1
                    continue
            
            # Get plant type and disease
            plant_type = plant_type.lower() if plant_type else None
            disease = disease.lower() if disease else 'healthy'
            
            # Validate plant type
            if plant_type not in ['potato', 'tomato']:
                skipped += 1
                continue
            
            # Create target directory
            target_dir = os.path.join(DATASET_DIR, plant_type, disease)
            os.makedirs(target_dir, exist_ok=True)
            
            # Copy image
            filename = os.path.basename(source_path)
            target_path = os.path.join(target_dir, filename)
            
            # Avoid duplicates
            if not os.path.exists(target_path):
                shutil.copy2(source_path, target_path)
                organized += 1
                if organized % 10 == 0:
                    print(f"  Organized {organized} images...")
            else:
                skipped += 1
                
        except Exception as e:
            errors += 1
            if image_path:
                print(f"  ⚠️  Error processing {image_path}: {e}")
            else:
                print(f"  ⚠️  Error processing image: {e}")
    
    print(f"\n✅ Organized {organized} images from database")
    if skipped > 0:
        print(f"   Skipped {skipped} images (duplicates or not found)")
    if errors > 0:
        print(f"   Errors: {errors}")
    
    return organized


def organize_by_plant_type_only():
    """Organize images by plant type only (when no database predictions)"""
    print("\nOrganizing images by plant type only...")
    print("(All images will be labeled as 'healthy' - you may want to manually review)")
    
    os.makedirs(DATASET_DIR, exist_ok=True)
    
    organized = 0
    
    if not os.path.exists(UPLOADS_DIR):
        print(f"❌ Uploads directory '{UPLOADS_DIR}' not found!")
        return 0
    
    for filename in os.listdir(UPLOADS_DIR):
        if not filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            continue
        
        # Extract plant type from filename
        filename_lower = filename.lower()
        if filename_lower.startswith('potato_'):
            plant_type = 'potato'
        elif filename_lower.startswith('tomato_'):
            plant_type = 'tomato'
        else:
            continue
        
        # Organize as 'healthy' (default)
        source_path = os.path.join(UPLOADS_DIR, filename)
        target_dir = os.path.join(DATASET_DIR, plant_type, 'healthy')
        os.makedirs(target_dir, exist_ok=True)
        
        target_path = os.path.join(target_dir, filename)
        if not os.path.exists(target_path):
            shutil.copy2(source_path, target_path)
            organized += 1
    
    print(f"✅ Organized {organized} images by plant type")
    return organized


if __name__ == "__main__":
    print("Organizing Images from Database")
    print("="*60)
    
    organized = organize_images_from_database()
    
    if organized and organized > 0:
        print("\n" + "="*60)
        print("✅ Images organized successfully!")
        print("\nNext steps:")
        print("1. Review the organized images:")
        print("   python prepare_dataset.py info")
        print("\n2. If needed, manually move images to correct disease folders")
        print("\n3. Train the model:")
        print("   python train_disease_model.py --epochs 30")
    else:
        print("\n⚠️  No images were organized.")
        print("   Make sure you have:")
        print("   - Images in the 'uploads/' directory")
        print("   - Predictions in the database (run some predictions first)")
