#!/usr/bin/env python3
"""
Create detailed review of partial matches for manual verification
"""

import json
from pathlib import Path

# Paths
PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"
THUMBNAIL_DATA = PROJECT_DIR / "thumbnail_mapping_bilingual.json"
MATCH_REPORT = PROJECT_DIR / "thumbnail_match_report.csv"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    print("Review Partial Matches - Phase 2")
    print("="*80)

    # Load data
    works_data = load_json(WORKS_JSON)
    thumbnail_data_list = load_json(THUMBNAIL_DATA)
    thumb_data_map = {t['number']: t for t in thumbnail_data_list}
    works_map = {w['id']: w for w in works_data['works']}

    # Load partial matches
    import csv
    partial_matches = []
    with open(MATCH_REPORT, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            if len(row) >= 8 and row[0].upper() == 'PARTIAL':
                try:
                    score = float(row[7])
                except (ValueError, IndexError):
                    score = 0
                partial_matches.append({
                    'thumb_num': row[1],
                    'thumb_title': row[2],
                    'thumb_year': row[3],
                    'work_id': row[4],
                    'work_title': row[5],
                    'work_year': row[6],
                    'score': score
                })

    # Sort by score (highest first)
    partial_matches.sort(key=lambda x: x['score'], reverse=True)

    print(f"Found {len(partial_matches)} partial matches\n")

    # Create detailed report
    report_lines = []
    report_lines.append("PARTIAL MATCHES REVIEW - Phase 2")
    report_lines.append("="*80)
    report_lines.append("")

    for i, match in enumerate(partial_matches, 1):
        thumb_num = match['thumb_num']
        work_id = match['work_id']

        report_lines.append(f"[{i}/{len(partial_matches)}] Match #{thumb_num} - Score: {match['score']}")
        report_lines.append("-"*80)

        # Thumbnail info
        thumb_data = thumb_data_map.get(thumb_num)
        if thumb_data:
            report_lines.append(f"THUMBNAIL #{thumb_num}:")
            report_lines.append(f"  Title EN: {thumb_data.get('title_en', 'N/A')}")
            report_lines.append(f"  Title IS: {thumb_data.get('title_is', 'N/A')}")
            report_lines.append(f"  Year: {thumb_data.get('year', 'N/A')}")
            report_lines.append(f"  Materials: {thumb_data.get('materials', 'N/A')}")
            report_lines.append(f"  Dimensions: {thumb_data.get('dimensions', 'N/A')}")
        else:
            report_lines.append(f"THUMBNAIL #{thumb_num}: No data found")

        report_lines.append("")

        # Work info
        work = works_map.get(work_id)
        if work:
            report_lines.append(f"WORK: {work_id}")
            report_lines.append(f"  Title EN: {work.get('title', {}).get('en', 'N/A')}")
            report_lines.append(f"  Title IS: {work.get('title', {}).get('is', 'N/A')}")
            report_lines.append(f"  Year: {work.get('year', 'N/A')}")
            materials_en = work.get('materials', {}).get('en', [])
            report_lines.append(f"  Materials: {materials_en}")
            report_lines.append(f"  Dimensions: {work.get('dimensions', 'N/A')}")
            report_lines.append(f"  Has images: {len(work.get('images', []))} images")
        else:
            report_lines.append(f"WORK: {work_id} - Not found")

        report_lines.append("")
        report_lines.append("RECOMMENDATION:")

        # Give recommendation based on score and data
        if match['score'] > 0.70:
            report_lines.append("  LIKELY MATCH - High similarity score")
        elif match['score'] > 0.60:
            report_lines.append("  POSSIBLE MATCH - Moderate similarity, verify details")
        else:
            report_lines.append("  UNLIKELY MATCH - Low similarity, check carefully")

        # Check year match
        if thumb_data and work:
            thumb_year = str(thumb_data.get('year', ''))
            work_year = str(work.get('year', ''))
            if thumb_year in work_year or work_year in thumb_year:
                report_lines.append("  Years match or overlap")
            else:
                report_lines.append(f"  WARNING: Year mismatch ({thumb_year} vs {work_year})")

        report_lines.append("")
        report_lines.append("="*80)
        report_lines.append("")

    # Save report
    output_file = PROJECT_DIR / "partial_matches_review.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report_lines))

    print(f"Review saved to: partial_matches_review.txt")
    print(f"\nTotal partial matches: {len(partial_matches)}")

    # Print some stats
    high_score = sum(1 for m in partial_matches if m['score'] > 0.70)
    medium_score = sum(1 for m in partial_matches if 0.60 < m['score'] <= 0.70)
    low_score = sum(1 for m in partial_matches if m['score'] <= 0.60)

    print(f"\nScore distribution:")
    print(f"  High (>0.70): {high_score} matches - LIKELY matches")
    print(f"  Medium (0.60-0.70): {medium_score} matches - POSSIBLE matches")
    print(f"  Low (<=0.60): {low_score} matches - UNLIKELY matches")

    # Print first few for preview
    print(f"\n{'='*80}")
    print("TOP 5 MATCHES (preview):")
    print(f"{'='*80}")
    for i, match in enumerate(partial_matches[:5], 1):
        print(f"{i}. #{match['thumb_num']} - {match['thumb_title']} ({match['thumb_year']})")
        print(f"   -> {match['work_id']} - {match['work_title']} ({match['work_year']})")
        print(f"   Score: {match['score']}")
        print()

if __name__ == '__main__':
    main()
