#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Read thumbnail texts from DOCX files and match to works.json
Add thumbnail_number field to each work
"""

import json
import re
import sys
from pathlib import Path
from docx import Document
from difflib import SequenceMatcher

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
        return []

    doc = Document(docx_path)
    thumbnails = []
    seen_numbers = set()  # Track which numbers we've already found

    # Pattern to match thumbnail numbers (must be followed by title text, not dimensions)
    # This ensures we don't match:
    # - "25 x 25 x 7 cm" as entry #25 (number followed by x)
    # - "1. 230 x 270 cm" as entry #1 (number followed by another number)
    # Must be followed by a letter (start of title), but NOT 'x'/'X' (dimensions)
    # Exclude x/X from both uppercase and lowercase ranges
    number_pattern = re.compile(r'^#?(\d+)[\.\s\)]+(?=[A-WYZa-wy-zÁ-Þá-þ])')

    current_number = None
    current_title = None
    current_text = []

    for para in doc.paragraphs:
        text = para.text.strip()

        if not text:
            continue

        # Check if this is a thumbnail number
        match = number_pattern.match(text)

        if match:
            matched_number = match.group(1)

            # Only use the FIRST match for each number
            if matched_number in seen_numbers:
                continue  # Skip this duplicate

            # Save previous entry if exists
            if current_number and current_title:
                thumbnails.append({
                    'number': current_number,
                    'title': current_title,
                    'text': ' '.join(current_text),
                    'language': language
                })

            # Start new entry
            current_number = matched_number
            seen_numbers.add(current_number)
            # Remove number from title
            current_title = number_pattern.sub('', text).strip()
            current_text = []
        else:
            # Continuation of current entry
            current_text.append(text)

    # Don't forget last entry
    if current_number and current_title:
        thumbnails.append({
            'number': current_number,
            'title': current_title,
            'text': ' '.join(current_text),
            'language': language
        })

    return thumbnails

def fuzzy_match(str1, str2):
    """Calculate fuzzy match score between two strings"""
    if not str1 or not str2:
        return 0.0

    s1 = str1.lower().strip()
    s2 = str2.lower().strip()

    return SequenceMatcher(None, s1, s2).ratio()

def match_work_to_thumbnail(work, thumbnails_is, thumbnails_en):
    """Find best matching thumbnail for a work"""
    work_title_is = work.get('title', {}).get('is', '').lower().strip()
    work_title_en = work.get('title', {}).get('en', '').lower().strip()
    work_year = work.get('year', '')

    best_match = None
    best_score = 0.0
    best_lang = None

    # Try matching Icelandic title
    for thumb in thumbnails_is:
        thumb_title = thumb['title'].lower().strip()
        score = fuzzy_match(work_title_is, thumb_title)

        if score > best_score:
            best_score = score
            best_match = thumb
            best_lang = 'IS'

    # Try matching English title
    for thumb in thumbnails_en:
        thumb_title = thumb['title'].lower().strip()
        score = fuzzy_match(work_title_en, thumb_title)

        if score > best_score:
            best_score = score
            best_match = thumb
            best_lang = 'EN'

    return best_match, best_score, best_lang

def main():
    print("Match Thumbnails from DOCX Files")
    print("="*80)

    # Parse DOCX files
    print("\nParsing Icelandic DOCX...")
    thumbnails_is = parse_docx_thumbnails(DOCX_IS, 'IS')
    print(f"  Found {len(thumbnails_is)} Icelandic thumbnail entries")

    print("\nParsing English DOCX...")
    thumbnails_en = parse_docx_thumbnails(DOCX_EN, 'EN')
    print(f"  Found {len(thumbnails_en)} English thumbnail entries")

    # Load works
    print("\nLoading works.json...")
    works_data = load_json(WORKS_JSON)
    print(f"  Found {len(works_data['works'])} works")

    # Match works to thumbnails
    print("\n" + "="*80)
    print("MATCHING WORKS TO THUMBNAILS")
    print("="*80)

    matched_count = 0
    high_confidence = 0  # score >= 0.8
    medium_confidence = 0  # 0.6 <= score < 0.8
    low_confidence = 0  # score < 0.6

    for idx, work in enumerate(works_data['works']):
        work_id = work['id']
        work_title_en = work.get('title', {}).get('en', '')
        work_title_is = work.get('title', {}).get('is', '')

        # Try to match
        match, score, lang = match_work_to_thumbnail(work, thumbnails_is, thumbnails_en)

        if match and score >= 0.5:  # Minimum threshold
            # Add thumbnail_number to work
            works_data['works'][idx]['thumbnail_number'] = match['number']
            matched_count += 1

            # Categorize by confidence
            if score >= 0.8:
                high_confidence += 1
                confidence = "HIGH"
            elif score >= 0.6:
                medium_confidence += 1
                confidence = "MEDIUM"
            else:
                low_confidence += 1
                confidence = "LOW"

            print(f"\n#{match['number']} -> {work_id}")
            print(f"  Work: {work_title_en} / {work_title_is}")
            print(f"  Thumb: {match['title']} ({lang})")
            print(f"  Score: {score:.2f} ({confidence})")
        else:
            print(f"\nX NO MATCH: {work_id}")
            print(f"  Title: {work_title_en} / {work_title_is}")
            if match:
                print(f"  Best: #{match['number']} {match['title']} (score: {score:.2f})")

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
    print(f"Total works: {len(works_data['works'])}")
    print(f"Matched: {matched_count}")
    print(f"  High confidence (>=0.8): {high_confidence}")
    print(f"  Medium confidence (0.6-0.8): {medium_confidence}")
    print(f"  Low confidence (<0.6): {low_confidence}")
    print(f"Unmatched: {len(works_data['works']) - matched_count}")

if __name__ == '__main__':
    main()
