#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Process Vasi original image - create medium and thumb versions
"""

import sys
from pathlib import Path
from PIL import Image

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
IMAGES_DIR = PROJECT_DIR / "images" / "vasi_ceramic"

def main():
    print("Processing Vasi original image")
    print("=" * 80)

    original_dir = IMAGES_DIR / "original"
    medium_dir = IMAGES_DIR / "medium"
    thumb_dir = IMAGES_DIR / "thumbs"

    # Create medium and thumb dirs if needed
    medium_dir.mkdir(parents=True, exist_ok=True)
    thumb_dir.mkdir(parents=True, exist_ok=True)

    # Find original image
    original_path = original_dir / "vasi-original.jpg"
    if not original_path.exists():
        print(f"ERROR: Original image not found at {original_path}")
        return False

    print(f"Found: {original_path.name}")

    # Create filenames
    medium_path = medium_dir / "vasi-medium.jpg"
    thumb_path = thumb_dir / "vasi-thumb.jpg"

    # Open image
    img = Image.open(original_path)
    print(f"Original size: {img.size}")

    # Create medium version (800px max dimension)
    medium_img = img.copy()
    medium_img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_img.save(medium_path, quality=90, optimize=True)
    print(f"Created medium: {medium_path.name} ({medium_img.size})")

    # Create thumbnail (300px max dimension)
    thumb_img = img.copy()
    thumb_img.thumbnail((300, 300), Image.Resampling.LANCZOS)
    thumb_img.save(thumb_path, quality=85, optimize=True)
    print(f"Created thumb: {thumb_path.name} ({thumb_img.size})")

    print("\nSUCCESS!")
    return True

if __name__ == '__main__':
    main()
