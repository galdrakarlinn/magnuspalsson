#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import re
import sys

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

# Our pattern - must be followed by a letter (positive lookahead), but NOT 'x' or 'X' (dimensions)
# Exclude x/X from both uppercase and lowercase ranges
pattern = re.compile(r'^#?(\d+)[\.\s\)]+(?=[A-WYZa-wy-zÁ-Þá-þ])')

# Test texts
texts = [
    '1 Dulargerfi, Tros 1962',
    '1. 230 x 270 cm 2. 230 x 186 cm',
    '25 x 25 x 7 cm',
    '5 Tæm 1964',
    '25 Vænting 1969'
]

for text in texts:
    m = pattern.match(text)
    if m:
        print(f'✓ MATCH: "{text}"')
        print(f'  Number: {m.group(1)}')
        # Extract title (everything after the matched part)
        title = pattern.sub('', text).strip()
        print(f'  Title: {title}')
    else:
        print(f'✗ NO MATCH: "{text}"')
    print()
