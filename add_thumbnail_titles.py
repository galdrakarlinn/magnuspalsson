#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Add thumbnail titles from DOCX files to works.json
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
DOCX_EN = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_EN_v7. 21.11.2026 .docx")

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def parse_docx_thumbnails(docx_path, language='IS'):
    """Parse thumbnail entries from DOCX file"""
    if not docx_path.exists():
        print(f"ERROR: File not found: {docx_path}")
        return {}

    doc = Document(docx_path)
    thumbnails = {}

    # Pattern to match thumbnail numbers (must be followed by title text, not dimensions)
    # This ensures we don't match:
    # - "25 x 25 x 7 cm" as entry #25 (number followed by x)
    # - "1. 230 x 270 cm" as entry #1 (number followed by another number)
    # Must be followed by a letter (start of title), but NOT 'x'/'X' (dimensions)
    # Exclude x/X from both uppercase and lowercase ranges
    number_pattern = re.compile(r'^#?(\d+)[\.\s\)]+(?=[A-WYZa-wy-zÁ-Þá-þ])')

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        match = number_pattern.match(text)
        if match:
            number = match.group(1)
            # Only use the FIRST match for each number (don't overwrite)
            if number not in thumbnails:
                title = number_pattern.sub('', text).strip()
                thumbnails[number] = title

    return thumbnails

def main():
    print("Add Thumbnail Titles to works.json")
    print("="*80)

    # Parse DOCX files
    print("\nParsing DOCX files...")
    thumbnails_is = parse_docx_thumbnails(DOCX_IS, 'IS')
    thumbnails_en = parse_docx_thumbnails(DOCX_EN, 'EN')
    print(f"  Icelandic: {len(thumbnails_is)} entries")
    print(f"  English: {len(thumbnails_en)} entries")

    # Load works
    print("\nLoading works.json...")
    works_data = load_json(WORKS_JSON)
    print(f"  Found {len(works_data['works'])} works")

    # Add thumbnail titles
    print("\n" + "="*80)
    print("ADDING THUMBNAIL TITLES")
    print("="*80)

    updated = 0

    for idx, work in enumerate(works_data['works']):
        thumb_num = work.get('thumbnail_number')

        if not thumb_num:
            continue

        title_is = thumbnails_is.get(thumb_num, '')
        title_en = thumbnails_en.get(thumb_num, '')

        if title_is or title_en:
            # Add thumbnail_title field
            works_data['works'][idx]['thumbnail_title'] = {
                'is': title_is,
                'en': title_en
            }
            updated += 1

            print(f"#{thumb_num}: {work['id']}")
            print(f"  IS: {title_is}")
            print(f"  EN: {title_en}")

    # Save
    print("\n" + "="*80)
    print("Saving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS!")
    print()

    # Summary
    print("="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Works updated: {updated}")

if __name__ == '__main__':
    main()
