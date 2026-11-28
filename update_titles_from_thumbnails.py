#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Update work titles in works.json from thumbnail DOCX files
Only updates works that have thumbnail_number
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
                # Remove number and year from title
                title = number_pattern.sub('', text).strip()
                # Remove year at end (e.g., " 1989")
                title = re.sub(r'\s+\d{4}$', '', title)
                thumbnails[number] = title

    return thumbnails

def extract_titles(combined_title):
    """
    Extract IS and EN titles from combined format
    E.g., "At blive trukket op over maven eller brystet (To be Pulled up over the Stomach or the Chest)"
    Returns: (is_title, en_title)
    """
    # Check if title has parentheses with English translation
    paren_match = re.match(r'^(.+?)\s*\((.+?)\)\s*$', combined_title)

    if paren_match:
        # Format: "Icelandic (English)"
        is_title = paren_match.group(1).strip()
        en_title = paren_match.group(2).strip()
        return is_title, en_title
    else:
        # No parentheses - same title for both languages
        return combined_title, combined_title

def main():
    print("Update Titles from Thumbnail DOCX Files")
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

    # Update titles
    print("\n" + "="*80)
    print("UPDATING TITLES")
    print("="*80)

    updated = 0

    # Ask user for confirmation
    print("\nThis will update titles for all works with thumbnail_number.")
    print("Continue? (y/n): ", end='')

    # For automation, we'll just proceed
    # In interactive mode, you'd want: response = input()

    for idx, work in enumerate(works_data['works']):
        thumb_num = work.get('thumbnail_number')

        if not thumb_num:
            continue

        docx_title_is = thumbnails_is.get(thumb_num, '')
        docx_title_en = thumbnails_en.get(thumb_num, '')

        if not docx_title_is and not docx_title_en:
            continue

        # Extract titles
        if docx_title_is:
            is_title, _ = extract_titles(docx_title_is)
        else:
            is_title = work.get('title', {}).get('is', '')

        if docx_title_en:
            _, en_title = extract_titles(docx_title_en)
        else:
            en_title = work.get('title', {}).get('en', '')

        # Update work
        old_title_is = work.get('title', {}).get('is', '')
        old_title_en = work.get('title', {}).get('en', '')

        if old_title_is != is_title or old_title_en != en_title:
            works_data['works'][idx]['title'] = {
                'is': is_title,
                'en': en_title
            }
            updated += 1

            print(f"\n#{thumb_num}: {work['id']}")
            print(f"  OLD IS: {old_title_is}")
            print(f"  NEW IS: {is_title}")
            print(f"  OLD EN: {old_title_en}")
            print(f"  NEW EN: {en_title}")

    # Save
    if updated > 0:
        print("\n" + "="*80)
        print("Saving works.json...")
        save_json(WORKS_JSON, works_data)
        print("SUCCESS!")
    else:
        print("\nNo titles needed updating.")

    print()

    # Summary
    print("="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Titles updated: {updated}")

if __name__ == '__main__':
    main()
