"""Check detailed training progress"""
import os
import glob
from datetime import datetime
from pathlib import Path

models_dir = "models"
print("="*60)
print("TRAINING PROGRESS REPORT")
print("="*60)
print()

# Get all model files
model_files = glob.glob(os.path.join(models_dir, "disease_classifier_*.h5"))
model_files = [f for f in model_files if "latest" not in f.lower()]

if model_files:
    # Sort by modification time
    model_files.sort(key=os.path.getmtime, reverse=True)
    
    print(f"Found {len(model_files)} trained models")
    print()
    
    # Latest model
    latest = model_files[0]
    latest_time = datetime.fromtimestamp(os.path.getmtime(latest))
    latest_size = os.path.getsize(latest) / (1024 * 1024)
    
    print("LATEST MODEL:")
    print(f"  File: {os.path.basename(latest)}")
    print(f"  Size: {latest_size:.2f} MB")
    print(f"  Last saved: {latest_time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Calculate time since last save
    time_since = datetime.now() - latest_time
    hours = time_since.total_seconds() / 3600
    minutes = (time_since.total_seconds() % 3600) / 60
    
    print(f"  Time since last save: {int(hours)}h {int(minutes)}m")
    print()
    
    # Model size indicates training phase
    if latest_size > 50:
        print("STATUS: Fine-tuned model (52 MB)")
        print("  - This indicates training completed fine-tuning phase")
        print("  - Model has been fully trained")
    elif latest_size > 20:
        print("STATUS: Initial training model (23-24 MB)")
        print("  - This indicates initial training phase")
        print("  - Fine-tuning may still be in progress")
    else:
        print("STATUS: Unknown model size")
    
    print()
    
    # Check for training sessions today
    today_models = [f for f in model_files 
                   if datetime.fromtimestamp(os.path.getmtime(f)).date() == datetime.now().date()]
    
    print(f"Training sessions today: {len(today_models)}")
    if today_models:
        print("  Models saved today:")
        for m in today_models[:5]:  # Show last 5
            mtime = datetime.fromtimestamp(os.path.getmtime(m))
            msize = os.path.getsize(m) / (1024 * 1024)
            print(f"    - {os.path.basename(m)} ({msize:.2f} MB) at {mtime.strftime('%H:%M:%S')}")
    
    print()
    
    # Estimate training progress
    print("ESTIMATED TRAINING STATUS:")
    if latest_size > 50:
        print("  ✅ Training appears COMPLETE")
        print("  ✅ Both initial training and fine-tuning phases finished")
        print("  ✅ Model is ready to use")
    else:
        print("  ⏳ Training may still be in progress")
        print("  ⏳ Or training stopped before fine-tuning")
    
else:
    print("No model files found")

print()
print("="*60)
print("NOTE: To see exact epoch count, check training output or logs")
print("="*60)





