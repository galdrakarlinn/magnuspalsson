#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fix works.json to remove second image entries for bilabok works
"""

import json
import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"

# Work IDs that need fixing
WORK_IDS_TO_FIX = [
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
    print("Fixing bilabok works.json entries")
    print("=" * 80)

    # Load works
    works_data = load_json(WORKS_JSON)

    for work in works_data['works']:
        if work['id'] in WORK_IDS_TO_FIX:
            print(f"\nFixing {work['id']}:")

            if len(work['images']) > 1:
                print(f"  Before: {len(work['images'])} images")
                # Keep only first image
                work['images'] = [work['images'][0]]
                # Remove " - View 1" / " - Mynd 1" from caption
                work['images'][0]['caption']['en'] = work['images'][0]['caption']['en'].replace(' - View 1', '')
                work['images'][0]['caption']['is'] = work['images'][0]['caption']['is'].replace(' - Mynd 1', '')
                print(f"  After: {len(work['images'])} images")
                print(f"  Caption EN: {work['images'][0]['caption']['en']}")
                print(f"  Caption IS: {work['images'][0]['caption']['is']}")

    # Save
    print("\nSaving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS! Fixed all bilabok entries")

if __name__ == '__main__':
    main()
