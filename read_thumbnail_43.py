#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Read thumbnail 43 from DOCX files
"""

import sys
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

# Read EN version
en_doc = Document('C:/Users/veiga/Downloads/Thumbnails Frances/thumbnail_texts_EN_v7. 21.11.2026 .docx')
en_text = '\n'.join([p.text for p in en_doc.paragraphs])

# Find thumbnail 43 in EN
start = en_text.find('43 ')
end = en_text.find('44 ') if '44 ' in en_text else len(en_text)
en_43 = en_text[start:end] if start != -1 else 'Not found'

print("=" * 80)
print("THUMBNAIL 43 - ENGLISH")
print("=" * 80)
print(en_43.strip())
print()

# Read IS version
is_doc = Document('C:/Users/veiga/Downloads/Thumbnails Frances/thumbnail_texts_IS_v7_21.11.2026.docx')
is_text = '\n'.join([p.text for p in is_doc.paragraphs])

# Find thumbnail 43 in IS
start = is_text.find('43 ')
end = is_text.find('44 ') if '44 ' in is_text else len(is_text)
is_43 = is_text[start:end] if start != -1 else 'Not found'

print("=" * 80)
print("THUMBNAIL 43 - ICELANDIC")
print("=" * 80)
print(is_43.strip())
