#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate thumbnails for automobile images in bilabok folders
"""

import sys
from pathlib import Path
from PIL import Image

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
IMAGES_DIR = PROJECT_DIR / "images"

# Map of work folders and their automobile images that need thumbs
WORKS = {
    "bilabok_blondungur_1969": [
        "automobile-carburettor-medium.jpg",
        "automobile-carburettor-open-medium.jpg"
    ],
    "bilabok_dekk_1969": [
        "automobile-tyre-1-medium.jpg",
        "automobile-tyre-2-medium.jpg"
    ],
    "bilabok_felga_1969": [
        "automobile-rim-1-medium.jpg",
        "automobile-rim-2-medium.jpg"
    ],
    "bilabok_kupling_1969": [
        "automobile-clutch-medium.jpg",
        "automobile-clutch-closed-medium.jpg"
    ],
    "bilabok_numeraplata_1969": [
        "automobile-numberplate-1-medium.jpg",
        "automobile-numberplate-2-medium.jpg"
    ],
    "bilabok_rafgeymir_1969": [
        "automobile-battery-1-medium.jpg",
        "automobile-battery-2-medium.jpg"
    ]
}

def generate_thumb(medium_path, thumb_path):
    """Generate thumbnail from medium image"""
    img = Image.open(medium_path)
    img_thumb = img.copy()
    img_thumb.thumbnail((300, 300), Image.Resampling.LANCZOS)
    thumb_path.parent.mkdir(parents=True, exist_ok=True)
    img_thumb.save(thumb_path, 'JPEG', quality=85)
    print(f"  Created: {thumb_path.name}")

def main():
    print("Generating automobile thumbnails for bilabok works")
    print("=" * 80)

    for work_id, medium_files in WORKS.items():
        work_dir = IMAGES_DIR / work_id
        medium_dir = work_dir / "medium"
        thumbs_dir = work_dir / "thumbs"

        print(f"\n{work_id}:")

        for medium_file in medium_files:
            medium_path = medium_dir / medium_file
            thumb_file = medium_file.replace("-medium.jpg", "-thumb.jpg")
            thumb_path = thumbs_dir / thumb_file

            if not medium_path.exists():
                print(f"  WARNING: Medium not found: {medium_file}")
                continue

            generate_thumb(medium_path, thumb_path)

    print("\n" + "=" * 80)
    print("SUCCESS! All automobile thumbnails generated")

if __name__ == '__main__':
    main()
