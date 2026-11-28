#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Check images for a specific work
"""

import json
import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"

def main():
    work_id = "tarnung-camoflas-tros-1962"

    works_data = json.load(open(WORKS_JSON, encoding='utf-8'))
    work = next((w for w in works_data['works'] if w['id'] == work_id), None)

    if not work:
        print(f"Work {work_id} not found")
        return

    print(f"Work: {work['id']}")
    print(f"Title: {work['title']['en']}")
    print(f"Total images: {len(work.get('images', []))}")
    print("\nImages:")

    for i, img in enumerate(work.get('images', [])):
        caption_en = img.get('caption', {}).get('en', 'No caption')
        url = img.get('url', '')
        print(f"{i+1}. {caption_en}")
        print(f"   URL: {url}")

if __name__ == '__main__':
    main()
