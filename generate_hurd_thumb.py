#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate thumbnail for door image
"""

import sys
from pathlib import Path
from PIL import Image

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
MEDIUM = PROJECT_DIR / "images" / "bilabok_hurd_1969" / "medium" / "automobile-lr-05-medium.jpg"
THUMB = PROJECT_DIR / "images" / "bilabok_hurd_1969" / "thumbs" / "automobile-lr-05-thumb.jpg"

def main():
    print("Generating door thumbnail...")

    img = Image.open(MEDIUM)
    img_thumb = img.copy()
    img_thumb.thumbnail((300, 300), Image.Resampling.LANCZOS)
    THUMB.parent.mkdir(parents=True, exist_ok=True)
    img_thumb.save(THUMB, 'JPEG', quality=85)

    print(f"Created: {THUMB}")
    print("SUCCESS!")

if __name__ == '__main__':
    main()
