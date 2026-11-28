#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Delete all book-thumbnail images from the 7 bilabok underscore folders
"""

import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
IMAGES_DIR = PROJECT_DIR / "images"

# All 7 bilabok works
WORKS = [
    "bilabok_blondungur_1969",
    "bilabok_dekk_1969",
    "bilabok_felga_1969",
    "bilabok_hurd_1969",
    "bilabok_kupling_1969",
    "bilabok_numeraplata_1969",
    "bilabok_rafgeymir_1969"
]

def main():
    print("Deleting all book-thumbnail images from bilabok folders")
    print("=" * 80)

    total_deleted = 0

    for work_id in WORKS:
        work_dir = IMAGES_DIR / work_id
        medium_dir = work_dir / "medium"
        thumbs_dir = work_dir / "thumbs"

        print(f"\n{work_id}:")

        # Delete from medium folder
        if medium_dir.exists():
            for file in medium_dir.glob("*book-thumbnail*"):
                print(f"  Deleting medium: {file.name}")
                file.unlink()
                total_deleted += 1

        # Delete from thumbs folder
        if thumbs_dir.exists():
            for file in thumbs_dir.glob("*book-thumbnail*"):
                print(f"  Deleting thumb: {file.name}")
                file.unlink()
                total_deleted += 1

    print("\n" + "=" * 80)
    print(f"SUCCESS! Deleted {total_deleted} book-thumbnail files")

if __name__ == '__main__':
    main()
