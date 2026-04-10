import os
from PIL import Image

# Folders
folders = ["dataset/accident", "dataset/no_accident"]

MIN_SIZE = 100   # remove very small images
TARGET_SIZE = (224, 224)

for folder in folders:
    print(f"\nCleaning: {folder}")
    
    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)
        
        try:
            with Image.open(file_path) as img:
                # Convert to RGB (important)
                img = img.convert("RGB")
                
                # Check size
                if img.width < MIN_SIZE or img.height < MIN_SIZE:
                    os.remove(file_path)
                    print(f"Removed small: {file}")
                    continue
                
                # Resize
                img = img.resize(TARGET_SIZE)
                img.save(file_path)
        
        except Exception as e:
            # Remove corrupted images
            os.remove(file_path)
            print(f"Removed corrupted: {file}")

print("\n✅ Dataset cleaned successfully!")