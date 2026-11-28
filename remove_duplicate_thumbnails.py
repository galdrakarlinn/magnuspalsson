#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Remove duplicate book thumbnail images from works
Keep only the first occurrence of each thumbnail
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

def main():
    print("Remove Duplicate Book Thumbnail Images")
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

        # Track seen thumbnail images by their URL
        seen_urls = set()
        cleaned_images = []
        removed_count = 0

        for img in images:
            url = img.get('url', '')
            caption = img.get('caption', {}).get('en', '')

            # Check if this is a book thumbnail image
            is_thumbnail = 'book-thumbnail' in url or 'Book thumbnail' in caption

            if is_thumbnail:
                # For thumbnails, check if we've seen this URL before
                if url in seen_urls:
                    removed_count += 1
                    continue  # Skip duplicate
                seen_urls.add(url)

            cleaned_images.append(img)

        if removed_count > 0:
            works_data['works'][idx]['images'] = cleaned_images
            works_cleaned += 1
            total_removed += removed_count
            print(f"{work['id']}: Removed {removed_count} duplicate thumbnails (kept {len(cleaned_images)} images)")

    # Save
    if total_removed > 0:
        print(f"\n{'='*80}")
        print("Saving works.json...")
        save_json(WORKS_JSON, works_data)
        print("SUCCESS!")
    else:
        print("\nNo duplicate thumbnails found.")

    # Summary
    print(f"\n{'='*80}")
    print("SUMMARY")
    print("="*80)
    print(f"Works cleaned: {works_cleaned}")
    print(f"Total duplicates removed: {total_removed}")

if __name__ == '__main__':
    main()
