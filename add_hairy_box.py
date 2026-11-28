#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Add Hairy box work (#18) to works.json
"""

import json
import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def main():
    print("Adding Hairy box work #18")
    print("="*80)

    # Load works
    works_data = load_json(WORKS_JSON)

    # Create new work entry
    new_work = {
        "id": "hairy-box-1967",
        "title": {
            "en": "Hairy box",
            "is": "Loðinn kassi"
        },
        "year": 1967,
        "dimensions": "~27 x 27 x 26 cm",
        "thumbnail_number": "18",
        "book_thumbnail_number": "18",
        "description": {
            "en": "",
            "is": ""
        },
        "images": [
            {
                "url": "images/hairy-box-1967/medium/hairy-box-1967-book-thumbnail-medium.jpg",
                "caption": {
                    "en": "Book thumbnail #18",
                    "is": "Smámynd úr bók #18"
                },
                "thumbnail": "images/hairy-box-1967/thumbs/hairy-box-1967-book-thumbnail-thumb.jpg",
                "photographer": "Book publication",
                "year": "1967"
            }
        ],
        "tags": [
            "book-thumbnail-added"
        ],
        "category": [
            "sculpture"
        ],
        "materials": {
            "en": [
                "cuboid acrylic glass, mixed media"
            ],
            "is": [
                "kassalaga akrýlgler, blönduð tækni"
            ]
        },
        "medium": {
            "en": [
                "cuboid acrylic glass, mixed media"
            ],
            "is": [
                "kassalaga akrýlgler, blönduð tækni"
            ]
        },
        "ownership": {
            "owner": "whereabouts unknown",
            "owner_en": "whereabouts unknown",
            "owner_is": "ekki vitað hvar"
        },
        "contentStatus": "draft",
        "mediaStatus": "has images"
    }

    # Add work to list
    works_data['works'].append(new_work)

    # Save
    print("Saving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS! Added Hairy box work #18")

if __name__ == '__main__':
    main()
