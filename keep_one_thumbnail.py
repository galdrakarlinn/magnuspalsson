#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Keep only ONE book thumbnail image per work (the last/best one)
Remove all other book thumbnail duplicates
"""

import json
import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def is_book_thumbnail(img):
    """Check if image is a book thumbnail"""
    url = img.get('url', '')
    caption = img.get('caption', {}).get('en', '')
    return 'book-thumbnail' in url or 'Book thumbnail' in caption

def main():
    print("Keep Only ONE Book Thumbnail Per Work")
    print("="*80)

    # Load works
    works_data = load_json(WORKS_JSON)
    print(f"Found {len(works_data['works'])} works")

    total_removed = 0
    works_cleaned = 0

    for idx, work in enumerate(works_data['works']):
        images = work.get('images', [])

        if not images:
            continue

        # Separate book thumbnails from other images
        thumbnails = []
        other_images = []

        for img in images:
            if is_book_thumbnail(img):
                thumbnails.append(img)
            else:
                other_images.append(img)

        # If we have more than 1 thumbnail, keep only the last one
        if len(thumbnails) > 1:
            removed_count = len(thumbnails) - 1
            best_thumbnail = thumbnails[-1]  # Keep the last one

            # Rebuild images list: other images first, then the one thumbnail at the end
            new_images = other_images + [best_thumbnail]
            works_data['works'][idx]['images'] = new_images

            works_cleaned += 1
            total_removed += removed_count
            print(f"{work['id']}: Kept 1 thumbnail, removed {removed_count} duplicates ({len(new_images)} total images)")

    # Save
    if total_removed > 0:
        print(f"\n{'='*80}")
        print("Saving works.json...")
        save_json(WORKS_JSON, works_data)
        print("SUCCESS!")
    else:
        print("\nNo work has more than 1 thumbnail.")

    # Summary
    print(f"\n{'='*80}")
    print("SUMMARY")
    print("="*80)
    print(f"Works cleaned: {works_cleaned}")
    print(f"Total thumbnails removed: {total_removed}")

if __name__ == '__main__':
    main()
