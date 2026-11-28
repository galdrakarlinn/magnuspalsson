#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test the fixed regex pattern
"""

import re
import sys
from pathlib import Path
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

DOCX_IS = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_IS_v7_21.11.2026.docx")

def parse_docx_thumbnails(docx_path):
    """Parse thumbnail entries from DOCX file with fixed pattern"""
    doc = Document(docx_path)
    thumbnails = {}

    # NEW pattern - must NOT be followed by 'x' or digit
    number_pattern = re.compile(r'^#?(\d+)[\.\s\)]+(?![x\d])')

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        match = number_pattern.match(text)
        if match:
            number = match.group(1)
            # Remove number from title
            title = number_pattern.sub('', text).strip()
            # Remove year at end (e.g., " 1989")
            title = re.sub(r'\s+\d{4}$', '', title)
            thumbnails[number] = title

    return thumbnails

def main():
    print("Testing Fixed Regex Pattern")
    print("="*80)

    thumbnails = parse_docx_thumbnails(DOCX_IS)

    # Check specific entries
    test_numbers = ['1', '5', '25', '86', '125']

    for num in test_numbers:
        if num in thumbnails:
            print(f"#{num}: {thumbnails[num]}")
        else:
            print(f"#{num}: NOT FOUND")

    # Show first 10 entries
    print("\n" + "="*80)
    print("First 10 thumbnail numbers found:")
    for i, (num, title) in enumerate(sorted(thumbnails.items(), key=lambda x: int(x[0]))[:10]):
        print(f"  #{num}: {title}")

    print(f"\nTotal thumbnails found: {len(thumbnails)}")

if __name__ == '__main__':
    main()
