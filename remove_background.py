#!/usr/bin/env python3
"""
Remove background from selected photos for Magnus Palsson works
"""
import os
from pathlib import Path

# Check if rembg is installed, if not provide instructions
try:
    from rembg import remove
    from PIL import Image
except ImportError:
    print("ERROR: Required packages not installed.")
    print("Please run: pip install rembg pillow")
    exit(1)

# Source and destination paths
SOURCE_DIR = r"C:\Users\veiga\Pictures\New Photos 8.11.26 Automobile except door, 2 Dogs"
OUTPUT_DIR = r"c:\Users\veiga\projects\magnuspalsson\images\processed"

# Selected photos
SELECTED_PHOTOS = [
    "Automobile clutch 1.JPG",
    "Automobile carburettor 2.JPG",
    "dog with jacket 2.JPG",
    "dog with shirt 3.JPG"
]

def process_image(input_path, output_path):
    """Remove background from image and save as PNG with transparency"""
    print(f"Processing: {input_path.name}")

    # Open image
    input_image = Image.open(input_path)

    # Remove background
    output_image = remove(input_image)

    # Save as PNG with transparency
    output_image.save(output_path, "PNG")
    print(f"  Saved to: {output_path}")

def main():
    # Create output directory if it doesn't exist
    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)

    print("Starting background removal process...")
    print(f"Output directory: {output_dir}\n")

    # Process each selected photo
    for photo_name in SELECTED_PHOTOS:
        input_path = Path(SOURCE_DIR) / photo_name

        if not input_path.exists():
            print(f"WARNING: File not found: {input_path}")
            continue

        # Create output filename (convert to PNG and clean name)
        clean_name = photo_name.replace(" ", "_").replace(".JPG", ".png")
        output_path = output_dir / clean_name

        try:
            process_image(input_path, output_path)
        except Exception as e:
            print(f"ERROR processing {photo_name}: {e}")

    print("\nBackground removal complete!")
    print(f"Processed images saved to: {output_dir}")

if __name__ == "__main__":
    main()
