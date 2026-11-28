#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Interactively fix years for works based on thumbnail DOCX entries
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
    number_pattern = re.compile(r'^#?(\d+)[\.\s\)]+(?=[A-WYZa-wy-zÁ-Þá-þ])')

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        match = number_pattern.match(text)
        if match:
            number = match.group(1)
            if number not in thumbnails:
                year_match = re.search(r'\b(\d{4})\s*$', text)
                year = year_match.group(1) if year_match else None
                title = number_pattern.sub('', text).strip()
                thumbnails[number] = {'title': title, 'year': year}

    return thumbnails

def normalize_year(year):
    """Normalize year to string format for comparison"""
    if year is None:
        return None
    year_str = str(year)
    match = re.search(r'(\d{4})', year_str)
    return match.group(1) if match else None

def main():
    print("Fix Thumbnail Years - Interactive Mode")
    print("="*80)

    # Parse DOCX
    thumbnails = parse_docx_with_years(DOCX_IS)

    # Load works
    works_data = load_json(WORKS_JSON)

    # Find mismatches
    mismatches = []
    for idx, work in enumerate(works_data['works']):
        thumb_num = work.get('thumbnail_number')
        if not thumb_num or thumb_num not in thumbnails:
            continue

        docx_year = thumbnails[thumb_num]['year']
        work_year = normalize_year(work.get('year'))

        if docx_year and work_year != docx_year:
            mismatches.append({
                'idx': idx,
                'id': work['id'],
                'thumb_num': thumb_num,
                'work_year': work.get('year'),
                'docx_year': docx_year,
                'title_is': work.get('title', {}).get('is', ''),
                'title_en': work.get('title', {}).get('en', '')
            })

    if not mismatches:
        print("\nNo year mismatches found!")
        return

    print(f"\nFound {len(mismatches)} works with year mismatches")
    print("\nFor each work, choose:")
    print("  y = update year to match DOCX")
    print("  n = keep current year")
    print("  r = remove thumbnail_number (work shouldn't be in book)")
    print("  q = quit without saving")
    print("="*80)

    updates = []
    removals = []

    for i, m in enumerate(mismatches):
        print(f"\n[{i+1}/{len(mismatches)}] #{m['thumb_num']}: {m['id']}")
        print(f"  Title IS: {m['title_is']}")
        print(f"  Title EN: {m['title_en']}")
        print(f"  Current year: {m['work_year']}")
        print(f"  DOCX year: {m['docx_year']}")

        while True:
            choice = input("  Action (y/n/r/q): ").lower().strip()
            if choice in ['y', 'n', 'r', 'q']:
                break
            print("  Invalid choice. Please enter y, n, r, or q")

        if choice == 'q':
            print("\nQuitting without saving...")
            return
        elif choice == 'y':
            updates.append(m)
        elif choice == 'r':
            removals.append(m)
        # 'n' means skip

    # Apply changes
    if updates or removals:
        print("\n" + "="*80)
        print("APPLYING CHANGES")
        print("="*80)

        for m in updates:
            works_data['works'][m['idx']]['year'] = m['docx_year']
            print(f"Updated #{m['thumb_num']} {m['id']}: {m['work_year']} → {m['docx_year']}")

        for m in removals:
            del works_data['works'][m['idx']]['thumbnail_number']
            if 'thumbnail_title' in works_data['works'][m['idx']]:
                del works_data['works'][m['idx']]['thumbnail_title']
            print(f"Removed thumbnail from {m['id']}")

        # Save
        print("\nSaving works.json...")
        save_json(WORKS_JSON, works_data)
        print("SUCCESS!")

        # Summary
        print("\n" + "="*80)
        print("SUMMARY")
        print("="*80)
        print(f"Years updated: {len(updates)}")
        print(f"Thumbnails removed: {len(removals)}")
    else:
        print("\nNo changes made.")

if __name__ == '__main__':
    main()
