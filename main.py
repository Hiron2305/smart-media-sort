import os
import shutil
import hashlib
from PIL import Image
import imagehash
import pillow_heif

pillow_heif.register_heif_opener()

# Configuration and Paths
SOURCE_FOLDERS = [
    r'C:\path\to\your\folder_1',
    r'C:\path\to\your\folder_2'
]
RESULT_FOLDER = r'C:\path\to\output_folder'

# Hashing and Utility Functions
def get_video_hash(filepath):
    hasher = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while chunk := f.read(65536):
                hasher.update(chunk)
        return hasher.hexdigest()
    except Exception:
        return None

def get_image_phash(filepath):
    try:
        with Image.open(filepath) as img:
            return str(imagehash.phash(img))
    except Exception:
        return None

def get_safe_filepath(folder, filename):
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    while os.path.exists(os.path.join(folder, new_filename)):
        new_filename = f"{base}_{counter}{ext}"
        counter += 1
    return os.path.join(folder, new_filename)

# File Processing Logic
def process_file(filepath, seen_photo_hashes, seen_video_hashes):
    filename = os.path.basename(filepath)
    ext = filename.lower().split('.')[-1]
    
    if ext in ['jpg', 'jpeg', 'png', 'heic', 'webp']:
        img_hash = get_image_phash(filepath)
        if not img_hash: return
        
        if img_hash in seen_photo_hashes:
            print(f"[-] Duplicate image skipped: {filename}")
            return
            
        seen_photo_hashes.add(img_hash)
        
        if ext == 'heic':
            new_filename = filename.rsplit('.', 1)[0] + '.jpg'
            new_path = get_safe_filepath(RESULT_FOLDER, new_filename)
            try:
                with Image.open(filepath) as img:
                    img.convert('RGB').save(new_path, 'JPEG', quality=95)
                print(f"[+] HEIC converted to JPEG: {os.path.basename(new_path)}")
            except Exception as e:
                print(f"[x] Conversion error {filename}: {e}")
        else:
            new_path = get_safe_filepath(RESULT_FOLDER, filename)
            shutil.copy2(filepath, new_path)
            print(f"[+] Image added: {os.path.basename(new_path)}")

    elif ext in ['mov', 'mp4', 'avi']:
        vid_hash = get_video_hash(filepath)
        if not vid_hash: return
        
        if vid_hash in seen_video_hashes:
            print(f"[-] Duplicate video skipped: {filename}")
            return
            
        seen_video_hashes.add(vid_hash)
        new_path = get_safe_filepath(RESULT_FOLDER, filename)
        shutil.copy2(filepath, new_path)
        print(f"[+] Video added: {os.path.basename(new_path)}")


def main():
    os.makedirs(RESULT_FOLDER, exist_ok=True)
    seen_photo_hashes = set()
    seen_video_hashes = set()
    
    print("Starting media sync process...")
    
    for folder in SOURCE_FOLDERS:
        if not os.path.exists(folder):
            print(f"\n[!] Directory not found, skipping: {folder}")
            continue
            
        print(f"\nScanning: {folder}")
        
        for root, _, files in os.walk(folder):
            for filename in files:
                filepath = os.path.join(root, filename)
                process_file(filepath, seen_photo_hashes, seen_video_hashes)

    print("\n" + "=" * 50)
    print(f"Process completed. Unique files saved to: {RESULT_FOLDER}")

if __name__ == '__main__':
    main()
