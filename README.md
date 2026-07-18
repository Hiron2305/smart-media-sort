# Smart Media Sort & Sync

A Python script designed to consolidate media files from multiple local directories into a single output folder while strictly eliminating duplicates. It utilizes cryptographic hashing for videos and perceptual hashing (Computer Vision) for images to detect duplicates even if they have been compressed or resized.

## Tech Stack
* **Python 3.x**
* **Pillow (PIL)** - Image processing.
* **imagehash** - Perceptual hashing algorithms.
* **pillow-heif** - Apple HEIC format support.

## How It Works
* **Video Processing (`.mov`, `.mp4`, `.avi`):** Uses SHA-256 to calculate byte-level hashes. Identical video files are detected and skipped.
* **Image Processing (`.jpg`, `.png`, `.webp`, `.heic`):** Uses Perceptual Hashing (pHash). This ensures that compressed copies and generated thumbnails are recognized as duplicates of the original image and are safely discarded.
* **Format Conversion:** Apple HEIC format files are automatically detected and converted to standard JPEG files on the fly.
* **Collision Resolution:** If two different files share the same name, the script appends a numeric counter to the filename to prevent accidental overwriting.
* **Deep Scanning:** The script uses `os.walk()` to traverse all nested subdirectories inside the provided source paths.

## Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/Hiron2305/smart-media-sort.git
    cd smart-media-sort
    ```

2. Install required dependencies:
    ```bash
    pip install Pillow imagehash pillow-heif
    ```

## Usage

1. Open `main.py` in your preferred text editor.
2. Edit the `SOURCE_FOLDERS` array to include the absolute paths of the directories you want to scan.
3. Edit the `RESULT_FOLDER` variable to specify the desired output directory.
4. Run the script:
    ```bash
    python main.py
    ```
