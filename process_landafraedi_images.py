#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Process Landafræði individual work images - create medium and thumb versions
"""

import sys
from pathlib import Path
from PIL import Image

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
IMAGES_DIR = PROJECT_DIR / "images"

WORKS = [
    "landafraedi_hinn_keltneski_andi",
    "landafraedi_sorg_kengurunnar",
    "landafraedi_von_lappanna",
    "landafraedi_truin_i_afganistan",
    "landafraedi_kaffiilmurinn_i_braseliu",
    "landafraedi_sonninn_i_joskunni"
]

def process_work(work_id):
    """Process images for one work"""
    print(f"\nProcessing {work_id}...")

    work_dir = IMAGES_DIR / work_id
    original_dir = work_dir / "original"
    medium_dir = work_dir / "medium"
    thumb_dir = work_dir / "thumbs"

    # Create medium and thumb dirs if needed
    medium_dir.mkdir(parents=True, exist_ok=True)
    thumb_dir.mkdir(parents=True, exist_ok=True)

    # Find original image
    original_files = list(original_dir.glob("*-original.jpg"))
    if not original_files:
        print(f"  WARNING: No original image found in {original_dir}")
        return False

    original_path = original_files[0]
    print(f"  Found: {original_path.name}")

    # Create filenames
    base_name = original_path.stem.replace("-original", "")
    medium_path = medium_dir / f"{base_name}-medium.jpg"
    thumb_path = thumb_dir / f"{base_name}-thumb.jpg"

    # Open image
    img = Image.open(original_path)
    print(f"  Original size: {img.size}")

    # Create medium version (800px max dimension)
    medium_img = img.copy()
    medium_img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_img.save(medium_path, quality=90, optimize=True)
    print(f"  Created medium: {medium_path.name} ({medium_img.size})")

    # Create thumbnail (300px max dimension)
    thumb_img = img.copy()
    thumb_img.thumbnail((300, 300), Image.Resampling.LANCZOS)
    thumb_img.save(thumb_path, quality=85, optimize=True)
    print(f"  Created thumb: {thumb_path.name} ({thumb_img.size})")

    return True

def main():
    print("Processing Landafræði individual work images")
    print("=" * 80)

    success_count = 0
    for work_id in WORKS:
        if process_work(work_id):
            success_count += 1

    print(f"\n{'=' * 80}")
    print(f"Successfully processed {success_count}/{len(WORKS)} works")

if __name__ == '__main__':
    main()
