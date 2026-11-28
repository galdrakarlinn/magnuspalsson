#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Find title mismatches between works.json and thumbnail_mapping.csv
"""

import json
import csv
import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"
CSV_FILE = PROJECT_DIR / "thumbnail_mapping.csv"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_csv(filepath):
    """Load CSV and return dict mapping thumbnail_number to entry"""
    thumbnails = {}
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) >= 3:
                thumb_num = row[0]
                en_title = row[1]
                is_title = row[2]
                thumbnails[thumb_num] = {
                    'en': en_title,
                    'is': is_title
                }
    return thumbnails

def main():
    print("Finding Title Mismatches")
    print("="*80)

    # Load data
    works_data = load_json(WORKS_JSON)
    csv_data = load_csv(CSV_FILE)

    mismatches = []

    for work in works_data['works']:
        thumb_num = work.get('thumbnail_number')
        if not thumb_num or thumb_num not in csv_data:
            continue

        csv_entry = csv_data[thumb_num]
        work_title_en = work.get('title', {}).get('en', '')
        work_title_is = work.get('title', {}).get('is', '')

        # Check if titles match (case-insensitive, ignore extra spaces)
        csv_en = csv_entry['en'].strip()
        csv_is = csv_entry['is'].strip()

        mismatch = False
        mismatch_type = []

        # Check if CSV title is contained in work title or vice versa
        if csv_en and csv_en.lower() not in work_title_en.lower() and work_title_en.lower() not in csv_en.lower():
            mismatch = True
            mismatch_type.append('EN')

        if csv_is and csv_is.lower() != work_title_is.lower():
            mismatch = True
            mismatch_type.append('IS')

        if mismatch:
            mismatches.append({
                'thumb_num': thumb_num,
                'work_id': work['id'],
                'type': ', '.join(mismatch_type),
                'csv_en': csv_en,
                'csv_is': csv_is,
                'work_en': work_title_en,
                'work_is': work_title_is
            })

    # Print mismatches
    if mismatches:
        print(f"\nFound {len(mismatches)} title mismatches:\n")
        for m in mismatches[:20]:  # Show first 20
            print(f"#{m['thumb_num']}: {m['work_id']} [{m['type']}]")
            print(f"  CSV EN: {m['csv_en']}")
            print(f"  Work EN: {m['work_en']}")
            print(f"  CSV IS: {m['csv_is']}")
            print(f"  Work IS: {m['work_is']}")
            print()
    else:
        print("\nNo title mismatches found!")

    print(f"Total mismatches: {len(mismatches)}")

if __name__ == '__main__':
    main()
