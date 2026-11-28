#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Find all paragraphs starting with "1 " in DOCX
"""

import sys
import re
from pathlib import Path
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

DOCX_IS = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_IS_v7_21.11.2026.docx")

def main():
    print("Finding all paragraphs starting with '1 ' in DOCX")
    print("="*80)

    if not DOCX_IS.exists():
        print(f"ERROR: File not found: {DOCX_IS}")
        return

    doc = Document(DOCX_IS)

    pattern = re.compile(r'^1[\.\s\)]')
    matches = []

    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if pattern.match(text):
            matches.append((i, text))

    print(f"Found {len(matches)} paragraphs starting with '1 ':\n")
    for i, (line_num, text) in enumerate(matches):
        print(f"{i+1}. Line {line_num}: {text}")

if __name__ == '__main__':
    main()
