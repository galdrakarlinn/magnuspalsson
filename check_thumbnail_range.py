#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Check what thumbnail numbers are in DOCX files
"""

import sys
import re
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

# Read EN version
en_doc = Document('C:/Users/veiga/Downloads/Thumbnails Frances/thumbnail_texts_EN_v7. 21.11.2026 .docx')
en_text = '\n'.join([p.text for p in en_doc.paragraphs])

# Find all thumbnail numbers
numbers = re.findall(r'^(\d+)\.', en_text, re.MULTILINE)
numbers = [int(n) for n in numbers]

print("Thumbnail numbers found in EN DOCX:")
print(f"Range: {min(numbers)} - {max(numbers)}")
print(f"Count: {len(numbers)}")
print(f"Last 10: {sorted(numbers)[-10:]}")
