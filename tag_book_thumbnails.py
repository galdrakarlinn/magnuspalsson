#!/usr/bin/env python3
"""
Add tag 'book-thumbnail-added' to all works that have book thumbnails
and update their searchText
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

def has_book_thumbnail(work):
    """Check if work has any book thumbnail images"""
    if 'images' not in work:
        return False

    for img in work['images']:
        url = img.get('url', '')
        if 'book-thumbnail' in url:
            return True
    return False

def main():
    print("Tag works with book thumbnails")
    print("="*60)

    # Load data
    works_data = load_json(WORKS_JSON)

    tagged_count = 0

    for work in works_data['works']:
        if has_book_thumbnail(work):
            # Add tag if not already present
            if 'tags' not in work:
                work['tags'] = []

            if 'book-thumbnail-added' not in work['tags']:
                work['tags'].append('book-thumbnail-added')

                # Update searchText - preserve existing content
                search_text = work.get('searchText', '')
                if 'book thumbnail' not in search_text.lower():
                    # Keep existing searchText and append the tag
                    if search_text:
                        work['searchText'] = f"{search_text} book thumbnail added"
                    else:
                        work['searchText'] = "book thumbnail added"

                print(f"Tagged: {work['id']}")
                tagged_count += 1

    # Save
    if tagged_count > 0:
        print(f"\n{'='*60}")
        print(f"Saving works.json with {tagged_count} tagged works...")
        save_json(WORKS_JSON, works_data)
        print("SUCCESS!")
    else:
        print("\nNo works to tag")

    print(f"\nTotal works tagged: {tagged_count}")

if __name__ == '__main__':
    main()
