#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Read thumbnail 41 from DOCX files
"""

import sys
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

# Read EN version
en_doc = Document('C:/Users/veiga/Downloads/Thumbnails Frances/thumbnail_texts_EN_v7. 21.11.2026 .docx')
en_text = '\n'.join([p.text for p in en_doc.paragraphs])

# Find thumbnail 41 in EN
start = en_text.find('41.')
end = en_text.find('42.') if '42.' in en_text else len(en_text)
en_41 = en_text[start:end] if start != -1 else 'Not found'

print("=" * 80)
print("THUMBNAIL 41 - ENGLISH")
print("=" * 80)
print(en_41)
print()

# Read IS version
is_doc = Document('C:/Users/veiga/Downloads/Thumbnails Frances/thumbnail_texts_IS_v7_21.11.2026.docx')
is_text = '\n'.join([p.text for p in is_doc.paragraphs])

# Find thumbnail 41 in IS
start = is_text.find('41.')
end = is_text.find('42.') if '42.' in is_text else len(is_text)
is_41 = is_text[start:end] if start != -1 else 'Not found'

print("=" * 80)
print("THUMBNAIL 41 - ICELANDIC")
print("=" * 80)
print(is_41)
