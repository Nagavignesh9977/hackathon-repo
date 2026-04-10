import os
import shutil
import random

# Paths
base_dir = "dataset"
classes = ["accident", "no_accident"]

for cls in classes:
    src = os.path.join(base_dir, cls)
    images = os.listdir(src)
    
    random.shuffle(images)
    
    split = int(0.8 * len(images))  # 80% train, 20% test
    
    train_imgs = images[:split]
    test_imgs = images[split:]
    
    # Create folders
    os.makedirs(f"{base_dir}/train/{cls}", exist_ok=True)
    os.makedirs(f"{base_dir}/test/{cls}", exist_ok=True)
    
    # Move files
    for img in train_imgs:
        shutil.copy(os.path.join(src, img), f"{base_dir}/train/{cls}/{img}")
    
    for img in test_imgs:
        shutil.copy(os.path.join(src, img), f"{base_dir}/test/{cls}/{img}")

print("✅ Dataset split completed!")