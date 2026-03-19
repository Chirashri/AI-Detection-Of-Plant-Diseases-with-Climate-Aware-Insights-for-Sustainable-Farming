"""
Script to help prepare and organize the dataset for training.
This script can download a sample dataset or help organize existing images.
"""
import os
import shutil
import urllib.request
import zipfile
from pathlib import Path
from disease_database import TOMATO_POTATO_DISEASES

DATASET_DIR = "dataset"
SAMPLE_DATASET_URL = "https://github.com/spMohanty/PlantVillage-Dataset/archive/master.zip"

def create_dataset_structure():
    """Create the directory structure for the dataset"""
    print("Creating dataset directory structure...")
    
    os.makedirs(DATASET_DIR, exist_ok=True)
    
    for plant in ['potato', 'tomato']:
        plant_dir = os.path.join(DATASET_DIR, plant)
        os.makedirs(plant_dir, exist_ok=True)
        
        for disease in TOMATO_POTATO_DISEASES[plant].keys():
            disease_dir = os.path.join(plant_dir, disease)
            os.makedirs(disease_dir, exist_ok=True)
            print(f"  Created: {disease_dir}")
    
    print(f"\n✅ Dataset structure created in '{DATASET_DIR}'")
    print("\nNext steps:")
    print("1. Download or collect images for each disease class")
    print("2. Place images in the corresponding directories:")
    print(f"   {DATASET_DIR}/potato/healthy/")
    print(f"   {DATASET_DIR}/potato/early_blight/")
    print(f"   {DATASET_DIR}/tomato/healthy/")
    print("   etc.")
    print("\n3. Run: python train_disease_model.py")


def download_sample_dataset():
    """Download a sample dataset (PlantVillage)"""
    print("This would download a sample dataset.")
    print("For now, please manually download and organize your dataset.")
    print("\nRecommended sources:")
    print("1. PlantVillage Dataset: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset")
    print("2. Plant Pathology 2020: https://www.kaggle.com/c/plant-pathology-2020-fgvc7")
    print("3. Create your own dataset by collecting images")


def organize_existing_images(source_dir, target_dir=DATASET_DIR):
    """Organize existing images into the dataset structure"""
    if not os.path.exists(source_dir):
        print(f"❌ Source directory '{source_dir}' not found!")
        return
    
    create_dataset_structure()
    
    print(f"\nOrganizing images from '{source_dir}'...")
    
    # Look for images with naming patterns like:
    # potato_healthy_001.jpg, tomato_early_blight_002.jpg, etc.
    image_extensions = ('.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG')
    
    organized = 0
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            if file.lower().endswith(image_extensions):
                file_path = os.path.join(root, file)
                file_lower = file.lower()
                
                # Try to extract plant and disease from filename
                found = False
                for plant in ['potato', 'tomato']:
                    if plant in file_lower:
                        for disease in TOMATO_POTATO_DISEASES[plant].keys():
                            if disease.replace('_', '') in file_lower or disease in file_lower:
                                target_path = os.path.join(
                                    target_dir, plant, disease, file
                                )
                                shutil.copy2(file_path, target_path)
                                organized += 1
                                found = True
                                break
                        if found:
                            break
                
                if not found:
                    print(f"  ⚠️  Could not categorize: {file}")
    
    print(f"\n✅ Organized {organized} images")
    print(f"Check '{target_dir}' for the organized dataset")


def print_dataset_info():
    """Print information about the current dataset"""
    if not os.path.exists(DATASET_DIR):
        print(f"❌ Dataset directory '{DATASET_DIR}' not found!")
        return
    
    print(f"\nDataset information for '{DATASET_DIR}':")
    print("="*60)
    
    total_images = 0
    for plant in ['potato', 'tomato']:
        plant_dir = os.path.join(DATASET_DIR, plant)
        if not os.path.exists(plant_dir):
            continue
        
        print(f"\n{plant.upper()}:")
        for disease in TOMATO_POTATO_DISEASES[plant].keys():
            disease_dir = os.path.join(plant_dir, disease)
            if os.path.exists(disease_dir):
                images = [f for f in os.listdir(disease_dir) 
                         if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
                count = len(images)
                total_images += count
                print(f"  {disease}: {count} images")
            else:
                print(f"  {disease}: 0 images (directory missing)")
    
    print(f"\nTotal images: {total_images}")
    print("="*60)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "create":
            create_dataset_structure()
        elif command == "organize":
            if len(sys.argv) > 2:
                source_dir = sys.argv[2]
                organize_existing_images(source_dir)
            else:
                print("Usage: python prepare_dataset.py organize <source_directory>")
        elif command == "info":
            print_dataset_info()
        else:
            print("Unknown command. Use: create, organize, or info")
    else:
        print("Dataset Preparation Script")
        print("="*60)
        print("\nCommands:")
        print("  python prepare_dataset.py create    - Create dataset structure")
        print("  python prepare_dataset.py organize <dir> - Organize images from directory")
        print("  python prepare_dataset.py info      - Show dataset information")
        print("\nExample:")
        print("  python prepare_dataset.py create")
        print("  # Then manually add images to dataset/potato/healthy/, etc.")
        print("  python prepare_dataset.py info")





