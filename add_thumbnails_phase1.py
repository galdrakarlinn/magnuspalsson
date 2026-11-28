#!/usr/bin/env python3
"""
Phase 1: Add thumbnails to exact matches (Semi-automated)

This script helps add book thumbnails to works that have been confirmed as exact matches.
It will:
1. Show you each match for confirmation
2. Copy the thumbnail image
3. Create medium (800px) and thumb (200px) versions
4. Add image entry to works.json
5. Optionally update dimensions from book data

Usage: python add_thumbnails_phase1.py [--auto] [--limit N]
"""

import json
import os
import sys
import shutil
from PIL import Image
from pathlib import Path

# Paths
PROJECT_DIR = Path(__file__).parent
THUMBNAIL_SOURCE = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\Thumbnail images 10.10.26 updated 15.11.26")
IMAGES_DIR = PROJECT_DIR / "images"
WORKS_JSON = PROJECT_DIR / "works.json"
MATCH_RESULTS = PROJECT_DIR / "thumbnail_work_matches.json"
THUMBNAIL_DATA = PROJECT_DIR / "thumbnail_mapping_bilingual.json"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def find_thumbnail_image(thumb_num):
    """Find the actual image file for a thumbnail number"""
    # Try with leading zero (01, 02, etc.)
    num_padded = str(thumb_num).zfill(2) if str(thumb_num).isdigit() else str(thumb_num)

    for file in THUMBNAIL_SOURCE.iterdir():
        # Match: "1 Title", "01 Title", "1. Title", "01. Title", "29a Title", etc.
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

    # Create directories if needed
    medium_dir.mkdir(parents=True, exist_ok=True)
    thumb_dir.mkdir(parents=True, exist_ok=True)

    # Determine output filename
    ext = source_path.suffix
    base_name = f"{work_id}-book-thumbnail"
    medium_path = medium_dir / f"{base_name}-medium{ext}"
    thumb_path = thumb_dir / f"{base_name}-thumb{ext}"

    # Open and resize
    img = Image.open(source_path)

    # Create medium version (800px max dimension)
    medium_img = img.copy()
    medium_img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_img.save(medium_path, quality=90, optimize=True)

    # Create thumbnail (200px max dimension)
    thumb_img = img.copy()
    thumb_img.thumbnail((200, 200), Image.Resampling.LANCZOS)
    thumb_img.save(thumb_path, quality=85, optimize=True)

    return medium_path, thumb_path

def add_image_to_work(work, medium_path, thumb_path, thumb_data):
    """Add image entry to work's images array"""
    if 'images' not in work:
        work['images'] = []

    # Create relative paths
    rel_medium = str(medium_path.relative_to(PROJECT_DIR)).replace('\\', '/')
    rel_thumb = str(thumb_path.relative_to(PROJECT_DIR)).replace('\\', '/')

    # Create image entry
    image_entry = {
        "url": rel_medium,
        "caption": {
            "en": f"Book thumbnail - {thumb_data.get('title_en', '')}",
            "is": f"Smámynd úr bók - {thumb_data.get('title_is', '')}"
        },
        "thumbnail": rel_thumb,
        "photographer": "Book publication",
        "year": str(thumb_data.get('year', ''))
    }

    # Add to beginning of images array
    work['images'].insert(0, image_entry)

    return work

def update_dimensions(work, thumb_data):
    """Update work dimensions from book data if available"""
    thumb_dims = thumb_data.get('dimensions', '')
    if thumb_dims and thumb_dims.strip():
        current_dims = work.get('dimensions')
        print(f"    Current dimensions: {current_dims}")
        print(f"    Book dimensions: {thumb_dims}")

        response = input("    Update dimensions from book? (y/n): ").strip().lower()
        if response == 'y':
            work['dimensions'] = thumb_dims
            print("    Updated")
    return work

def process_match(match_info, thumb_data_map, works_data, auto_mode=False):
    """Process a single exact match"""
    thumb_num = match_info['thumb_num']
    work_id = match_info['best_match']['work_id']

    # Get thumbnail data
    thumb_data = thumb_data_map.get(thumb_num)
    if not thumb_data:
        print(f"WARNING: No thumbnail data for #{thumb_num}")
        return False

    # Find work in works.json
    work = None
    for w in works_data['works']:
        if w['id'] == work_id:
            work = w
            break

    if not work:
        print(f"WARNING: Work {work_id} not found in works.json")
        return False

    # Find thumbnail image file
    image_file = find_thumbnail_image(thumb_num)
    if not image_file:
        print(f"WARNING: No image file found for thumbnail #{thumb_num}")
        return False

    # Show match info
    print(f"\n{'='*60}")
    print(f"Thumbnail #{thumb_num}: {thumb_data.get('title_en', 'N/A')}")
    print(f"-> Work: {work_id}")
    print(f"   {work.get('title', {}).get('en', 'N/A')}")
    print(f"   Current images: {len(work.get('images', []))}")
    print(f"   Source file: {image_file.name}")
    print(f"{'='*60}")

    if not auto_mode:
        response = input("Add this thumbnail? (y/n/q): ").strip().lower()
        if response == 'q':
            return 'quit'
        if response != 'y':
            return False

    try:
        # Create resized images
        print("  Creating resized versions...")
        medium_path, thumb_path = create_resized_images(image_file, work_id)

        # Add to work
        print("  Adding to works.json...")
        work = add_image_to_work(work, medium_path, thumb_path, thumb_data)

        # Optionally update dimensions
        if not auto_mode:
            work = update_dimensions(work, thumb_data)

        print("  SUCCESS!")
        return True

    except Exception as e:
        print(f"  ERROR: {e}")
        return False

def main():
    auto_mode = '--auto' in sys.argv
    limit = None

    # Check for --limit argument
    for i, arg in enumerate(sys.argv):
        if arg == '--limit' and i+1 < len(sys.argv):
            limit = int(sys.argv[i+1])

    print("Phase 1: Add Thumbnails to Exact Matches")
    print("="*60)

    # Load data
    print("Loading data...")
    match_results = load_json(MATCH_RESULTS)
    thumbnail_data_list = load_json(THUMBNAIL_DATA)
    works_data = load_json(WORKS_JSON)

    # Create thumbnail lookup map
    thumb_data_map = {t['number']: t for t in thumbnail_data_list}

    exact_matches = match_results['exact_matches']
    total = len(exact_matches)

    if limit:
        exact_matches = exact_matches[:limit]
        print(f"Processing first {limit} of {total} exact matches")
    else:
        print(f"Found {total} exact matches")

    if auto_mode:
        print("AUTO MODE: Will process all without prompts")
    else:
        print("MANUAL MODE: Will ask for confirmation")

    # Process matches
    success_count = 0
    skip_count = 0

    for i, match in enumerate(exact_matches, 1):
        print(f"\n[{i}/{len(exact_matches)}]")
        result = process_match(match, thumb_data_map, works_data, auto_mode)

        if result == 'quit':
            print("\nQuitting...")
            break
        elif result:
            success_count += 1
        else:
            skip_count += 1

    # Save updated works.json
    if success_count > 0:
        print(f"\n{'='*60}")
        print(f"Saving works.json with {success_count} new thumbnails...")
        save_json(WORKS_JSON, works_data)
        print("Saved!")

    # Summary
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    print(f"Processed: {success_count + skip_count}")
    print(f"Success: {success_count}")
    print(f"Skipped: {skip_count}")
    print(f"\nNext steps:")
    print(f"1. Review the changes in works.json")
    print(f"2. Test on localhost")
    print(f"3. If good, run with more works or --auto mode")

if __name__ == '__main__':
    main()
