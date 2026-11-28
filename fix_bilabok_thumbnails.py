#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Remove thumbnail field from second image in each bilabok work
"""

import json
import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"

BILABOK_IDS = [
    "bilabok_blondungur_1969",
    "bilabok_dekk_1969",
    "bilabok_felga_1969",
    "bilabok_kupling_1969",
    "bilabok_numeraplata_1969",
    "bilabok_rafgeymir_1969"
]

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def main():
    print("Removing thumbnail field from second images in bilabok works")
    print("=" * 80)

    works_data = load_json(WORKS_JSON)

    for work in works_data['works']:
        if work['id'] in BILABOK_IDS:
            print(f"\n{work['id']}:")

            if len(work['images']) >= 2:
                # Remove thumbnail field from second image
                if 'thumbnail' in work['images'][1]:
                    del work['images'][1]['thumbnail']
                    print(f"  Removed thumbnail from image #2")
                    print(f"  Image #1 has thumbnail: {'thumbnail' in work['images'][0]}")
                    print(f"  Image #2 has thumbnail: {'thumbnail' in work['images'][1]}")

    print("\nSaving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS!")

if __name__ == '__main__':
    main()
