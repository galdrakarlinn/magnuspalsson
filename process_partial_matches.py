#!/usr/bin/env python3
"""
Interactive processing of partial matches
User confirms if thumbnail matches work, then adds thumbnail
"""

import json
from pathlib import Path
from PIL import Image
import sys

# Paths
PROJECT_DIR = Path(__file__).parent
THUMBNAIL_SOURCE = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\Thumbnail images 10.10.26 updated 15.11.26")
IMAGES_DIR = PROJECT_DIR / "images"
WORKS_JSON = PROJECT_DIR / "works.json"
THUMBNAIL_DATA = PROJECT_DIR / "thumbnail_mapping_bilingual.json"
MATCH_REPORT = PROJECT_DIR / "thumbnail_match_report.csv"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def find_thumbnail_image(thumb_num):
    """Find the actual image file for a thumbnail number"""
    num_padded = str(thumb_num).zfill(2) if str(thumb_num).isdigit() else str(thumb_num)

    for file in THUMBNAIL_SOURCE.iterdir():
        if (file.name.startswith(f"{thumb_num} ") or
            file.name.startswith(f"{thumb_num}.") or
            file.name.startswith(f"{num_padded} ") or
            file.name.startswith(f"{num_padded}.")):
            return file
    return None

def create_resized_images(source_path, work_id):
    """Create medium and thumbnail versions of image"""
    work_dir = IMAGES_DIR / work_id
    medium_dir = work_dir / "medium"
    thumb_dir = work_dir / "thumbs"

    medium_dir.mkdir(parents=True, exist_ok=True)
    thumb_dir.mkdir(parents=True, exist_ok=True)

    ext = source_path.suffix
    base_name = f"{work_id}-book-thumbnail"
    medium_path = medium_dir / f"{base_name}-medium{ext}"
    thumb_path = thumb_dir / f"{base_name}-thumb{ext}"

    img = Image.open(source_path)

    # Medium version (800px)
    medium_img = img.copy()
    medium_img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_img.save(medium_path, quality=90, optimize=True)

    # Thumbnail (200px)
    thumb_img = img.copy()
    thumb_img.thumbnail((200, 200), Image.Resampling.LANCZOS)
    thumb_img.save(thumb_path, quality=85, optimize=True)

    return medium_path, thumb_path

def add_image_to_work(work, medium_path, thumb_path, thumb_data):
    """Add image entry to work's images array"""
    if 'images' not in work:
        work['images'] = []

    rel_medium = str(medium_path.relative_to(PROJECT_DIR)).replace('\\', '/')
    rel_thumb = str(thumb_path.relative_to(PROJECT_DIR)).replace('\\', '/')

    image_entry = {
        "url": rel_medium,
        "caption": {
            "en": f"Book thumbnail - {thumb_data.get('title_en', '')}",
            "is": f"Smamynd ur bok - {thumb_data.get('title_is', '')}"
        },
        "thumbnail": rel_thumb,
        "photographer": "Book publication",
        "year": str(thumb_data.get('year', ''))
    }

    work['images'].insert(0, image_entry)
    return work

def main():
    print("Process Partial Matches - Phase 2")
    print("="*80)

    # Load data
    works_data = load_json(WORKS_JSON)
    thumbnail_data_list = load_json(THUMBNAIL_DATA)
    thumb_data_map = {t['number']: t for t in thumbnail_data_list}
    works_map = {w['id']: w for w in works_data['works']}

    # Load partial matches
    partial_matches = []
    with open(MATCH_REPORT, 'r', encoding='utf-8') as f:
        lines = f.readlines()[1:]
        for line in lines:
            parts = line.strip().split(',')
            if len(parts) >= 7 and parts[0].upper() == 'PARTIAL':
                partial_matches.append({
                    'thumb_num': parts[1],
                    'thumb_title': parts[2],
                    'thumb_year': parts[3],
                    'work_id': parts[4],
                    'work_title': parts[5],
                    'work_year': parts[6],
                    'score': parts[7]
                })

    print(f"Found {len(partial_matches)} partial matches\n")

    confirmed_count = 0
    skipped_count = 0
    added_count = 0

    for i, match in enumerate(partial_matches, 1):
        thumb_num = match['thumb_num']
        work_id = match['work_id']

        print(f"\n[{i}/{len(partial_matches)}] Match #{thumb_num}")
        print("="*80)
        print(f"Thumbnail: #{thumb_num} - {match['thumb_title']} ({match['thumb_year']})")
        print(f"Work:      {work_id} - {match['work_title']} ({match['work_year']})")
        print(f"Score:     {match['score']}")
        print("="*80)

        # Get thumbnail data
        thumb_data = thumb_data_map.get(thumb_num)
        if not thumb_data:
            print(f"WARNING: No thumbnail data for #{thumb_num}")
            skipped_count += 1
            continue

        # Get work
        work_idx = None
        for idx, w in enumerate(works_data['works']):
            if w['id'] == work_id:
                work_idx = idx
                break

        if work_idx is None:
            print(f"WARNING: Work {work_id} not found")
            skipped_count += 1
            continue

        work = works_data['works'][work_idx]

        # Ask user
        response = input("\nIs this the same work? (y/n/q): ").strip().lower()

        if response == 'q':
            print("Quitting...")
            break
        elif response == 'y':
            confirmed_count += 1

            # Find image file
            image_file = find_thumbnail_image(thumb_num)
            if not image_file:
                print(f"WARNING: Image file not found for #{thumb_num}")
                skipped_count += 1
                continue

            try:
                # Create resized images
                print(f"Processing {image_file.name}...")
                medium_path, thumb_path = create_resized_images(image_file, work_id)

                # Add to work
                work = add_image_to_work(work, medium_path, thumb_path, thumb_data)
                works_data['works'][work_idx] = work

                # Add tag
                if 'tags' not in work:
                    work['tags'] = []
                if 'book-thumbnail-added' not in work['tags']:
                    work['tags'].append('book-thumbnail-added')

                added_count += 1
                print(f"SUCCESS - Added thumbnail to {work_id}")

            except Exception as e:
                print(f"ERROR: {e}")
                skipped_count += 1
        else:
            print("Skipped")
            skipped_count += 1

    # Save
    if added_count > 0:
        print(f"\n{'='*80}")
        print(f"Saving works.json with {added_count} new thumbnails...")
        save_json(WORKS_JSON, works_data)
        print("SUCCESS!")

    # Summary
    print(f"\n{'='*80}")
    print("SUMMARY")
    print(f"{'='*80}")
    print(f"Confirmed matches: {confirmed_count}")
    print(f"Thumbnails added: {added_count}")
    print(f"Skipped: {skipped_count}")

if __name__ == '__main__':
    main()
