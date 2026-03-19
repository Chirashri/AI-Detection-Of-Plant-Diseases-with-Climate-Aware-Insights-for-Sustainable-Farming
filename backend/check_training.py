"""Quick script to check training progress"""
import os
import glob
from pathlib import Path

models_dir = "models"
print("Checking training progress...\n")

# Check for model files
model_files = glob.glob(os.path.join(models_dir, "disease_classifier_*.h5"))
if model_files:
    print("✅ Model files found:")
    for f in sorted(model_files):
        size = os.path.getsize(f) / (1024 * 1024)  # MB
        mtime = os.path.getmtime(f)
        from datetime import datetime
        mod_time = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
        print(f"  - {os.path.basename(f)} ({size:.2f} MB, modified: {mod_time})")
else:
    print("⏳ No model files yet - training may still be in progress")

# Check for latest model
latest_model = os.path.join(models_dir, "disease_classifier_latest.h5")
if os.path.exists(latest_model):
    size = os.path.getsize(latest_model) / (1024 * 1024)
    print(f"\n✅ Latest model exists: {size:.2f} MB")
else:
    print("\n⏳ Latest model not created yet")

# Check for class mapping
mapping_file = os.path.join(models_dir, "disease_class_mapping.json")
if os.path.exists(mapping_file):
    print("✅ Class mapping file exists")
    import json
    with open(mapping_file, 'r') as f:
        mapping = json.load(f)
        print(f"   Classes: {len(mapping.get('classes', []))}")
else:
    print("⏳ Class mapping not created yet")

print("\n💡 Tip: Training may take 1-2 hours. Check back later!")





