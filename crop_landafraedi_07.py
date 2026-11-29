#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crop landafraedi-07-medium.jpg to remove floor and center the image
"""

import sys
from pathlib import Path
from PIL import Image

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
IMAGE_PATH = PROJECT_DIR / "images/landafraedi_series_1975/medium/landafraedi-07-medium.jpg"

def main():
    print("Cropping landafraedi-07-medium.jpg")
    print("=" * 80)

    # Open image
    img = Image.open(IMAGE_PATH)
    width, height = img.size
    print(f"Original size: {width} x {height}")

    # Crop from bottom (remove floor)
    # Let's remove about 15-20% from bottom and crop a bit from sides to center
    crop_bottom = int(height * 0.15)  # Remove 15% from bottom
    crop_sides = int(width * 0.05)    # Remove 5% from each side

    # Calculate crop box (left, top, right, bottom)
    left = crop_sides
    top = 0
    right = width - crop_sides
    bottom = height - crop_bottom

    print(f"Cropping to: left={left}, top={top}, right={right}, bottom={bottom}")

    # Crop image
    cropped = img.crop((left, top, right, bottom))
    print(f"Cropped size: {cropped.size}")

    # Save cropped image
    cropped.save(IMAGE_PATH, quality=90, optimize=True)
    print(f"Saved cropped image to {IMAGE_PATH}")

    # Create thumb version (300px max dimension)
    thumb_path = PROJECT_DIR / "images/landafraedi_series_1975/thumbs/landafraedi-07-thumb.jpg"
    thumb_img = cropped.copy()
    thumb_img.thumbnail((300, 300), Image.Resampling.LANCZOS)
    thumb_img.save(thumb_path, quality=85, optimize=True)
    print(f"Created thumb: {thumb_path} ({thumb_img.size})")

    print("\nSUCCESS!")

if __name__ == '__main__':
    main()
