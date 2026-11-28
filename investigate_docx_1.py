#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Investigate DOCX structure at the beginning (entries 1-3)
"""

import sys
from pathlib import Path
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

DOCX_IS = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_IS_v7_21.11.2026.docx")

def main():
    print("Investigating DOCX Structure - Beginning")
    print("="*80)

    if not DOCX_IS.exists():
        print(f"ERROR: File not found: {DOCX_IS}")
        return

    doc = Document(DOCX_IS)

    # Get first 30 paragraphs
    for i, para in enumerate(doc.paragraphs[:30]):
        text = para.text.strip()
        if text:  # Only print non-empty lines
            print(f"{i:3d}: {text}")

if __name__ == '__main__':
    main()
