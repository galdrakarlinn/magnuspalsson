#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Regenerate medium and thumb images for work #19 from its original
"""

import sys
from pathlib import Path
from PIL import Image

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORK_DIR = PROJECT_DIR / "images" / "untitled-plaster-sculpture-1967"

def main():
    print("Regenerating images for work #19 (Untitled plaster sculpture)")
    print("="*80)

    original_path = WORK_DIR / "original" / "19 Untitled plaster sculpture.jpg"

    if not original_path.exists():
        print(f"ERROR: Original not found: {original_path}")
        return

    print(f"Using original: {original_path}")

    # Open original
    img = Image.open(original_path)

    # Create medium (800px)
    img_medium = img.copy()
    img_medium.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_path = WORK_DIR / "medium" / "untitled-plaster-sculpture-1967-book-thumbnail-medium.jpg"
    img_medium.save(medium_path, 'JPEG', quality=85)
    print(f"Created medium: {medium_path}")

    # Create thumb (300px)
    img_thumb = img.copy()
    img_thumb.thumbnail((300, 300), Image.Resampling.LANCZOS)
    thumb_path = WORK_DIR / "thumbs" / "untitled-plaster-sculpture-1967-book-thumbnail-thumb.jpg"
    img_thumb.save(thumb_path, 'JPEG', quality=85)
    print(f"Created thumb: {thumb_path}")

    print("\nSUCCESS! Work #19 images regenerated from correct original")

if __name__ == '__main__':
    main()
