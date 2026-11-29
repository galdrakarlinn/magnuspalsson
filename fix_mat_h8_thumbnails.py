#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Remove thumbnail field from all Mát á H8 images except the book-thumbnail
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
    print("Removing thumbnail fields from non-book-thumbnail images in Mát á H8 work")
    print("=" * 80)

    works_data = load_json(WORKS_JSON)

    for work in works_data['works']:
        if work['id'] == 'mat-a-h8-skak-checkmate-1972-1972':
            print(f"\nFound work: {work['id']}")
            print(f"Total images: {len(work['images'])}")

            # Keep thumbnail only on first image (book-thumbnail)
            for i, img in enumerate(work['images']):
                if i == 0:
                    # First image should have thumbnail
                    if 'thumbnail' in img:
                        print(f"  Image #{i+1}: Keeping thumbnail (book-thumbnail)")
                    else:
                        print(f"  Image #{i+1}: ERROR - should have thumbnail!")
                else:
                    # Remove thumbnail from all other images
                    if 'thumbnail' in img:
                        del img['thumbnail']
                        print(f"  Image #{i+1}: Removed thumbnail")

    print("\nSaving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS!")

if __name__ == '__main__':
    main()
