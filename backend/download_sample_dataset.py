"""
Script to download a sample dataset for potato and tomato leaf diseases.
This script helps download the PlantVillage dataset from Kaggle.
"""
import os
import subprocess
import sys

def check_kaggle_installed():
    """Check if kaggle CLI is installed"""
    try:
        subprocess.run(['kaggle', '--version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def download_plantvillage_dataset():
    """Download PlantVillage dataset from Kaggle"""
    print("PlantVillage Dataset Download")
    print("="*60)
    
    if not check_kaggle_installed():
        print("\n❌ Kaggle CLI is not installed!")
        print("\nTo install:")
        print("  1. Install: pip install kaggle")
        print("  2. Set up Kaggle API credentials:")
        print("     - Go to https://www.kaggle.com/account")
        print("     - Click 'Create New API Token'")
        print("     - Save kaggle.json to ~/.kaggle/kaggle.json (or C:\\Users\\<user>\\.kaggle\\kaggle.json on Windows)")
        print("\nAlternatively, manually download from:")
        print("  https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset")
        return False
    
    print("\n✅ Kaggle CLI found")
    print("\nDownloading PlantVillage dataset...")
    print("This may take a while depending on your internet connection...")
    
    try:
        # Download the dataset
        subprocess.run([
            'kaggle', 'datasets', 'download',
            '-d', 'abdallahalidev/plantvillage-dataset',
            '-p', 'dataset_temp'
        ], check=True)
        
        print("\n✅ Dataset downloaded!")
        print("\nNext steps:")
        print("1. Extract the zip file")
        print("2. Organize images into the dataset structure")
        print("3. Run: python train_disease_model.py")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error downloading dataset: {e}")
        print("\nMake sure you have:")
        print("1. Kaggle account")
        print("2. API credentials set up")
        print("3. Accepted the dataset terms on Kaggle")
        return False

def print_manual_instructions():
    """Print manual download instructions"""
    print("\n" + "="*60)
    print("Manual Dataset Download Instructions")
    print("="*60)
    print("\n1. Go to: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset")
    print("2. Click 'Download' (you may need to accept terms)")
    print("3. Extract the zip file")
    print("4. Find potato and tomato leaf images in the extracted folder")
    print("5. Organize them into the dataset structure:")
    print("   dataset/potato/healthy/")
    print("   dataset/potato/early_blight/")
    print("   dataset/tomato/healthy/")
    print("   etc.")
    print("\n6. Run: python prepare_dataset.py info  (to check dataset)")
    print("7. Run: python train_disease_model.py   (to train model)")

if __name__ == "__main__":
    print("Sample Dataset Downloader")
    print("="*60)
    
    if len(sys.argv) > 1 and sys.argv[1] == "--manual":
        print_manual_instructions()
    else:
        if download_plantvillage_dataset():
            print("\n✅ Download successful!")
        else:
            print("\n⚠️  Automatic download failed. Showing manual instructions...")
            print_manual_instructions()





