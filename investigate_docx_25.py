#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Investigate DOCX structure around entry #25
"""

import sys
from pathlib import Path
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

DOCX_IS = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_IS_v7_21.11.2026.docx")

def main():
    print("Investigating DOCX Structure - Entry #25")
    print("="*80)

    if not DOCX_IS.exists():
        print(f"ERROR: File not found: {DOCX_IS}")
        return

    doc = Document(DOCX_IS)

    # Find section from #5 to #26
    in_section = False
    lines = []

    for para in doc.paragraphs:
        text = para.text.strip()

        # Start capturing at #5
        if text.startswith('5 ') or text.startswith('5.') or text.startswith('#5'):
            in_section = True
            print("\nFound start of section (#5)\n")

        if in_section:
            lines.append(text)

        # Stop at #26
        if text.startswith('26 ') or text.startswith('26.') or text.startswith('#26'):
            break

    print("Lines from #5 to #26:")
    print("-"*80)
    for i, line in enumerate(lines):
        if line:  # Only print non-empty lines
            print(f"{i:3d}: {line}")

    print("\n" + "="*80)
    print(f"Total lines captured: {len(lines)}")

if __name__ == '__main__':
    main()
