#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fix years for works based on thumbnail DOCX entries
Compare work year with DOCX year and update if different
"""

import json
import re
import sys
from pathlib import Path
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"
DOCX_IS = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_IS_v7_21.11.2026.docx")

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def parse_docx_with_years(docx_path):
    """Parse thumbnail entries with years from DOCX file"""
    if not docx_path.exists():
        print(f"ERROR: File not found: {docx_path}")
        return {}

    doc = Document(docx_path)
    thumbnails = {}

    # Pattern to match thumbnail numbers
    number_pattern = re.compile(r'^#?(\d+)[\.\s\)]+(?=[A-WYZa-wy-zÁ-Þá-þ])')

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        match = number_pattern.match(text)
        if match:
            number = match.group(1)
            # Only use the FIRST match for each number
            if number not in thumbnails:
                # Extract year from the text (last 4 digits)
                year_match = re.search(r'\b(\d{4})\s*$', text)
                year = year_match.group(1) if year_match else None

                # Remove number from title
                title = number_pattern.sub('', text).strip()

                thumbnails[number] = {
                    'title': title,
                    'year': year
                }

    return thumbnails

def normalize_year(year):
    """Normalize year to string format for comparison"""
    if year is None:
        return None
    year_str = str(year)
    # Extract first 4-digit year if it's a range like "1963-66"
    match = re.search(r'(\d{4})', year_str)
    return match.group(1) if match else None

def main():
    print("Fix Thumbnail Years")
    print("="*80)

    # Parse DOCX
    print("\nParsing DOCX file...")
    thumbnails = parse_docx_with_years(DOCX_IS)
    print(f"  Found {len(thumbnails)} thumbnail entries with years")

    # Load works
    print("\nLoading works.json...")
    works_data = load_json(WORKS_JSON)
    print(f"  Found {len(works_data['works'])} works")

    # Check years
    print("\n" + "="*80)
    print("CHECKING YEARS")
    print("="*80)

    year_mismatches = []
    year_updates = []

    for idx, work in enumerate(works_data['works']):
        thumb_num = work.get('thumbnail_number')
        if not thumb_num:
            continue

        if thumb_num not in thumbnails:
            continue

        docx_year = thumbnails[thumb_num]['year']
        work_year = normalize_year(work.get('year'))

        if docx_year and work_year != docx_year:
            year_mismatches.append({
                'id': work['id'],
                'thumb_num': thumb_num,
                'work_year': work.get('year'),
                'docx_year': docx_year,
                'title': work.get('title', {}).get('is', '')
            })

    # Display mismatches
    if year_mismatches:
        print(f"\nFound {len(year_mismatches)} works with year mismatches:\n")

        for m in year_mismatches:
            print(f"#{m['thumb_num']}: {m['id']}")
            print(f"  Title: {m['title']}")
            print(f"  Work year: {m['work_year']}")
            print(f"  DOCX year: {m['docx_year']}")
            print()

        # Ask for confirmation
        print("="*80)
        print("Do you want to update years to match DOCX? (y/n): ", end='')
        response = input()

        if response.lower() == 'y':
            # Update years
            for idx, work in enumerate(works_data['works']):
                thumb_num = work.get('thumbnail_number')
                if not thumb_num or thumb_num not in thumbnails:
                    continue

                docx_year = thumbnails[thumb_num]['year']
                work_year = normalize_year(work.get('year'))

                if docx_year and work_year != docx_year:
                    old_year = work.get('year')
                    works_data['works'][idx]['year'] = docx_year
                    year_updates.append(f"#{thumb_num} {work['id']}: {old_year} → {docx_year}")

            # Save
            if year_updates:
                print("\n" + "="*80)
                print("Saving works.json...")
                save_json(WORKS_JSON, works_data)
                print("SUCCESS!")
                print("\nUpdated years:")
                for update in year_updates:
                    print(f"  {update}")
    else:
        print("\nNo year mismatches found!")

    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Year mismatches found: {len(year_mismatches)}")
    print(f"Years updated: {len(year_updates)}")

if __name__ == '__main__':
    main()
