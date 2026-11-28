#!/usr/bin/env python3
"""
Compare titles between works.json and thumbnail_mapping_bilingual.json
Generate report showing differences
"""

import json
from pathlib import Path
from difflib import SequenceMatcher

# Paths
PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"
THUMBNAIL_DATA = PROJECT_DIR / "thumbnail_mapping_bilingual.json"
MATCH_REPORT = PROJECT_DIR / "thumbnail_match_report.csv"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_csv(filepath, rows):
    with open(filepath, 'w', encoding='utf-8') as f:
        for row in rows:
            f.write(','.join(str(cell) for cell in row) + '\n')

def similarity(a, b):
    """Calculate similarity ratio between two strings"""
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def main():
    print("Compare Titles - Works vs Book Thumbnails")
    print("="*80)

    # Load data
    works_data = load_json(WORKS_JSON)
    thumbnail_data_list = load_json(THUMBNAIL_DATA)

    # Create thumbnail lookup
    thumb_data_map = {t['number']: t for t in thumbnail_data_list}

    # Load match report to get the mappings
    matches = []
    with open(MATCH_REPORT, 'r', encoding='utf-8') as f:
        lines = f.readlines()[1:]  # Skip header
        for line in lines:
            parts = line.strip().split(',')
            if len(parts) >= 7 and parts[6] == 'exact':
                thumb_num = parts[0]
                work_id = parts[4]
                matches.append((thumb_num, work_id))

    print(f"Found {len(matches)} exact matches\n")

    # Compare titles
    report_rows = [["Thumb#", "Work ID", "Current Title (EN)", "Book Title (EN)", "Current Title (IS)", "Book Title (IS)", "Match?"]]

    different_count = 0

    for thumb_num, work_id in matches:
        thumb_data = thumb_data_map.get(thumb_num)
        if not thumb_data:
            continue

        # Find work
        work = None
        for w in works_data['works']:
            if w['id'] == work_id:
                work = w
                break

        if not work:
            continue

        # Get titles
        current_title_en = work.get('title', {}).get('en', '')
        current_title_is = work.get('title', {}).get('is', '')
        book_title_en = thumb_data.get('title_en', '')
        book_title_is = thumb_data.get('title_is', '')

        # Check if different
        en_similar = similarity(current_title_en, book_title_en) > 0.8
        is_similar = similarity(current_title_is, book_title_is) > 0.8

        match = "✓" if (en_similar and is_similar) else "✗"

        if not (en_similar and is_similar):
            different_count += 1
            print(f"#{thumb_num} - {work_id}")
            print(f"  Current EN: {current_title_en}")
            print(f"  Book EN:    {book_title_en}")
            print(f"  Current IS: {current_title_is}")
            print(f"  Book IS:    {book_title_is}")
            print()

        report_rows.append([
            thumb_num,
            work_id,
            current_title_en,
            book_title_en,
            current_title_is,
            book_title_is,
            match
        ])

    # Save report
    report_file = PROJECT_DIR / "title_comparison_report.csv"
    save_csv(report_file, report_rows)

    print("="*80)
    print(f"Total works compared: {len(matches)}")
    print(f"Titles that differ: {different_count}")
    print(f"\nReport saved to: title_comparison_report.csv")

if __name__ == '__main__':
    main()
