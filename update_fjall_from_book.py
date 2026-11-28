#!/usr/bin/env python3
"""
Update Fjöll work with data from book thumbnail
"""

import json
from pathlib import Path

# Paths
PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def main():
    print("Update Fjöll work with book data")
    print("="*60)

    # Load data
    works_data = load_json(WORKS_JSON)

    # Find work
    work = None
    for w in works_data['works']:
        if w['id'] == 'fjall_ceramic_pieces_1969_71':
            work = w
            break

    if not work:
        print("ERROR: Work not found")
        return

    print(f"Current title: {work['title']['en']} / {work['title']['is']}")
    print(f"Current year: {work.get('year')}")

    # Update from book data
    work['title'] = {
        "en": "Mountains",
        "is": "Fjöll"
    }
    work['year'] = "1969-2023"
    work['dimensions'] = "~12 x 12 x 35 cm"

    # Update materials
    work['materials'] = {
        "en": ["ceramic", "paint", "rubber"],
        "is": ["leir", "málning", "gúmmí"]
    }

    # Update ownership
    work['ownership'] = {
        "owner": "The National Gallery of Iceland, The Living Art Museum, private collections and the artist",
        "owner_is": "Listasafn Íslands, Nýlistasafnið, einkasöfn og höfundur",
        "owner_en": "The National Gallery of Iceland, The Living Art Museum, private collections and the artist"
    }

    # Update description
    work['description'] = {
        "en": "Ceramic pieces with mountain (fjall) themes, featuring various ceramic works with many variations.",
        "is": "Leirkúlur með fjallþemu, með ýmsum afbrigðum."
    }

    print(f"\nUpdated title: {work['title']['en']} / {work['title']['is']}")
    print(f"Updated year: {work['year']}")
    print(f"Updated materials: {work['materials']['en']}")
    print(f"Updated ownership: {work['ownership']['owner_en']}")

    # Save
    print("\nSaving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS!")

if __name__ == '__main__':
    main()
