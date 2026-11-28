#!/usr/bin/env python3
"""
Check what data is missing in thumbnail_mapping_bilingual.json
Generate report showing incomplete entries
"""

import json
from pathlib import Path

# Paths
PROJECT_DIR = Path(__file__).parent
THUMBNAIL_DATA = PROJECT_DIR / "thumbnail_mapping_bilingual.json"
MATCH_REPORT = PROJECT_DIR / "thumbnail_match_report.csv"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    print("Missing Data Report - Thumbnail Mapping")
    print("="*80)

    # Load data
    thumbnail_data_list = load_json(THUMBNAIL_DATA)

    # Load match report to get exact matches
    exact_matches = set()
    with open(MATCH_REPORT, 'r', encoding='utf-8') as f:
        lines = f.readlines()[1:]  # Skip header
        for line in lines:
            parts = line.strip().split(',')
            if len(parts) >= 2 and parts[0].upper() == 'EXACT':
                exact_matches.add(parts[1])

    print(f"Checking {len(exact_matches)} thumbnails with exact matches\n")

    # Check each thumbnail for missing data
    missing_report = []

    for thumb in thumbnail_data_list:
        thumb_num = thumb.get('number', '')

        # Only check thumbnails that have exact matches
        if thumb_num not in exact_matches:
            continue

        missing_fields = []

        # Check title
        if not thumb.get('title_en'):
            missing_fields.append('title_en')
        if not thumb.get('title_is'):
            missing_fields.append('title_is')

        # Check materials
        materials_en = thumb.get('materials', [])
        materials_is = thumb.get('materials_is', [])

        if not materials_en or len(materials_en) == 0:
            missing_fields.append('materials_en')
        if not materials_is or len(materials_is) == 0:
            missing_fields.append('materials_is')

        # Check dimensions
        if not thumb.get('dimensions') or not thumb.get('dimensions').strip():
            missing_fields.append('dimensions')
        if not thumb.get('dimensions_is') or not thumb.get('dimensions_is').strip():
            missing_fields.append('dimensions_is')

        # Check location/ownership
        if not thumb.get('location') or not thumb.get('location').strip():
            missing_fields.append('location_en')
        if not thumb.get('location_is') or not thumb.get('location_is').strip():
            missing_fields.append('location_is')

        # Check year
        if not thumb.get('year'):
            missing_fields.append('year')

        if missing_fields:
            missing_report.append({
                'number': thumb_num,
                'title_en': thumb.get('title_en', ''),
                'title_is': thumb.get('title_is', ''),
                'missing': missing_fields
            })

    # Print report
    if missing_report:
        print(f"Found {len(missing_report)} thumbnails with missing data:\n")

        for item in missing_report:
            print(f"#{item['number']} - {item['title_en']}")
            print(f"  Title IS: {item['title_is']}")
            print(f"  Missing: {', '.join(item['missing'])}")
            print()

        # Summary by field
        print("="*80)
        print("SUMMARY - Missing fields count:")
        print("="*80)

        field_counts = {}
        for item in missing_report:
            for field in item['missing']:
                field_counts[field] = field_counts.get(field, 0) + 1

        for field, count in sorted(field_counts.items(), key=lambda x: -x[1]):
            print(f"  {field}: {count} thumbnails")

        # Save detailed report
        report_file = PROJECT_DIR / "missing_thumbnail_data.txt"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("Missing Data in Thumbnail Mapping\n")
            f.write("="*80 + "\n\n")

            for item in missing_report:
                f.write(f"#{item['number']} - {item['title_en']}\n")
                f.write(f"  Title IS: {item['title_is']}\n")
                f.write(f"  Missing: {', '.join(item['missing'])}\n")
                f.write("\n")

        print(f"\nDetailed report saved to: missing_thumbnail_data.txt")

    else:
        print("No missing data found! All thumbnails are complete.")

    print(f"\nTotal thumbnails checked: {len(exact_matches)}")
    print(f"Thumbnails with missing data: {len(missing_report)}")

if __name__ == '__main__':
    main()
