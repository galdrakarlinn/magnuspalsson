#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Search for Sjálfsmynd in DOCX files
"""

import sys
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

# Read EN version
en_doc = Document('C:/Users/veiga/Downloads/Thumbnails Frances/thumbnail_texts_EN_v7. 21.11.2026 .docx')
en_text = '\n'.join([p.text for p in en_doc.paragraphs])

# Find Self Portrait in EN
start = en_text.lower().find('self portrait')
if start != -1:
    # Get context around it
    context_start = max(0, start - 100)
    context_end = min(len(en_text), start + 300)
    print("=" * 80)
    print("FOUND 'Self Portrait' in EN DOCX:")
    print("=" * 80)
    print(en_text[context_start:context_end])
    print()

# Read IS version
is_doc = Document('C:/Users/veiga/Downloads/Thumbnails Frances/thumbnail_texts_IS_v7_21.11.2026.docx')
is_text = '\n'.join([p.text for p in is_doc.paragraphs])

# Find Sjálfsmynd in IS
start = is_text.lower().find('sjálfsmynd')
if start != -1:
    # Get context around it
    context_start = max(0, start - 100)
    context_end = min(len(is_text), start + 300)
    print("=" * 80)
    print("FOUND 'Sjálfsmynd' in IS DOCX:")
    print("=" * 80)
    print(is_text[context_start:context_end])
