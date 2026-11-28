#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Keep only the first automobile thumb in each bilabok folder, delete all others
"""

import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
IMAGES_DIR = PROJECT_DIR / "images"

# Map each work to the thumb file we want to KEEP
KEEP_THUMBS = {
    "bilabok_blondungur_1969": "automobile-carburettor-thumb.jpg",
    "bilabok_dekk_1969": "automobile-tyre-1-thumb.jpg",
    "bilabok_felga_1969": "automobile-rim-1-thumb.jpg",
    "bilabok_hurd_1969": "automobile-lr-05-thumb.jpg",
    "bilabok_kupling_1969": "automobile-clutch-thumb.jpg",
    "bilabok_numeraplata_1969": "automobile-numberplate-1-thumb.jpg",
    "bilabok_rafgeymir_1969": "automobile-battery-1-thumb.jpg"
}

def main():
    print("Keeping only one thumb per bilabok folder")
    print("=" * 80)

    total_deleted = 0

    for work_id, keep_file in KEEP_THUMBS.items():
        work_dir = IMAGES_DIR / work_id
        thumbs_dir = work_dir / "thumbs"

        print(f"\n{work_id}:")
        print(f"  Keeping: {keep_file}")

        if not thumbs_dir.exists():
            print(f"  WARNING: thumbs dir not found")
            continue

        # Delete all thumbs EXCEPT the one we want to keep
        for file in thumbs_dir.glob("*"):
            if file.name != keep_file:
                print(f"  Deleting: {file.name}")
                file.unlink()
                total_deleted += 1

    print("\n" + "=" * 80)
    print(f"SUCCESS! Deleted {total_deleted} extra thumb files")
    print("Each bilabok folder now has exactly 1 thumb")

if __name__ == '__main__':
    main()
