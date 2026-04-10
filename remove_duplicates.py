import os
from PIL import Image
import imagehash

folders = ["dataset/accident", "dataset/no_accident"]

for folder in folders:
    print(f"\nChecking duplicates in: {folder}")
    
    hashes = {}
    
    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)
        
        try:
            with Image.open(file_path) as img:
                img_hash = imagehash.average_hash(img)
                
                if img_hash in hashes:
                    # Duplicate found → remove
                    os.remove(file_path)
                    print(f"Removed duplicate: {file}")
                else:
                    hashes[img_hash] = file
        
        except Exception:
            os.remove(file_path)
            print(f"Removed corrupted: {file}")

print("\n✅ Duplicate removal completed!")