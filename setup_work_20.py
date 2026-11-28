#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup work #20 (Untitled plaster sculpture #2) with separate folder
"""

import sys
from pathlib import Path
from PIL import Image

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
SOURCE = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\Thumbnail images 10.10.26 updated 15.11.26\20 Untitled plaster sculpture.jpg")
WORK_DIR = PROJECT_DIR / "images" / "untitled-plaster-sculpture-20-1967"

def main():
    print("Setting up work #20 (Untitled plaster sculpture)")
    print("="*80)

    # Create folder structure
    original_dir = WORK_DIR / "original"
    medium_dir = WORK_DIR / "medium"
    thumbs_dir = WORK_DIR / "thumbs"

    for d in [original_dir, medium_dir, thumbs_dir]:
        d.mkdir(parents=True, exist_ok=True)
        print(f"Created: {d}")

    # Copy original
    original_path = original_dir / "20 Untitled plaster sculpture.jpg"
    if SOURCE.exists():
        import shutil
        shutil.copy2(SOURCE, original_path)
        print(f"Copied original: {original_path}")
    else:
        print(f"ERROR: Source not found: {SOURCE}")
        return

    # Create medium (800px)
    img = Image.open(original_path)
    img_medium = img.copy()
    img_medium.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_path = medium_dir / "untitled-plaster-sculpture-20-1967-book-thumbnail-medium.jpg"
    img_medium.save(medium_path, 'JPEG', quality=85)
    print(f"Created medium: {medium_path}")

    # Create thumb (300px)
    img_thumb = img.copy()
    img_thumb.thumbnail((300, 300), Image.Resampling.LANCZOS)
    thumb_path = thumbs_dir / "untitled-plaster-sculpture-20-1967-book-thumbnail-thumb.jpg"
    img_thumb.save(thumb_path, 'JPEG', quality=85)
    print(f"Created thumb: {thumb_path}")

    print("\nSUCCESS! Work #20 folder is ready")

if __name__ == '__main__':
    main()
