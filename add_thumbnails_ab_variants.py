#!/usr/bin/env python3
"""
Add thumbnails for a/b variants

This script handles the special cases where thumbnails have 'a' and 'b' variants.
Based on user decisions for which images to use as thumbnails vs additional images.
"""

import json
import os
import sys
from PIL import Image
from pathlib import Path

# Paths
PROJECT_DIR = Path(__file__).parent
THUMBNAIL_SOURCE = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\Thumbnail images 10.10.26 updated 15.11.26")
IMAGES_DIR = PROJECT_DIR / "images"
WORKS_JSON = PROJECT_DIR / "works.json"
THUMBNAIL_DATA = PROJECT_DIR / "thumbnail_mapping_bilingual.json"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def find_image_file(filename):
    """Find image file by exact filename"""
    file_path = THUMBNAIL_SOURCE / filename
    if file_path.exists():
        return file_path
    return None

def create_resized_images(source_path, work_id, suffix=""):
    """Create medium and thumbnail versions of image"""
    work_dir = IMAGES_DIR / work_id
    medium_dir = work_dir / "medium"
    thumb_dir = work_dir / "thumbs"

    # Create directories if needed
    medium_dir.mkdir(parents=True, exist_ok=True)
    thumb_dir.mkdir(parents=True, exist_ok=True)

    # Determine output filename
    ext = source_path.suffix
    base_name = f"{work_id}-book-thumbnail{suffix}"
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

def add_image_to_work(work, medium_path, thumb_path, caption_en, caption_is, year="", is_primary=True):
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
            "en": caption_en,
            "is": caption_is
        },
        "thumbnail": rel_thumb,
        "photographer": "Book publication",
        "year": year
    }

    # Add to beginning if primary, otherwise to end
    if is_primary:
        work['images'].insert(0, image_entry)
    else:
        work['images'].append(image_entry)

    return work

def process_variant(work_id, filename, thumb_data, caption_suffix="", suffix="", is_primary=True):
    """Process a single a/b variant"""
    image_file = find_image_file(filename)
    if not image_file:
        print(f"  WARNING: Image file not found: {filename}")
        return False

    print(f"  Processing {filename}...")

    # Skip PDF files
    if image_file.suffix.lower() == '.pdf':
        print(f"  SKIPPED: PDF file cannot be processed as image")
        return False

    try:
        # Create resized images
        medium_path, thumb_path = create_resized_images(image_file, work_id, suffix)

        # Add to work
        caption_en = f"Book thumbnail - {thumb_data.get('title_en', '')}{caption_suffix}"
        caption_is = f"Smámynd úr bók - {thumb_data.get('title_is', '')}{caption_suffix}"

        return {
            'medium_path': medium_path,
            'thumb_path': thumb_path,
            'caption_en': caption_en,
            'caption_is': caption_is,
            'year': str(thumb_data.get('year', '')),
            'is_primary': is_primary
        }

    except Exception as e:
        print(f"  ERROR: {e}")
        return False

def main():
    print("Add Thumbnails for a/b Variants")
    print("="*60)

    # Load data
    print("Loading data...")
    works_data = load_json(WORKS_JSON)
    thumbnail_data_list = load_json(THUMBNAIL_DATA)

    # Create thumbnail lookup map
    thumb_data_map = {t['number']: t for t in thumbnail_data_list}

    # Define variants to process
    # Format: (thumb_num, work_id, [(filename, caption_suffix, suffix, is_primary), ...])
    variants = [
        # #4 Kál 1-4 - series with both images
        (4, "kal-1-1963", [
            ("04a Cabbage Kál1.jpg", " (Kál 1)", "-a", True),
            ("04b Cabbage Kál2.jpg", " (Kál 2)", "-b", False)
        ]),

        # #30 Automobile - use 30b as thumbnail for series
        (30, "automobile_bok_1970_74", [
            ("30b Automobile.JPG", "", "-b", True)
        ]),

        # #35 Landafræði - series with both images
        (35, "landafraedi-series-1975", [
            ("35a Geography series Landafræði - serie.jpg", " (Geography series)", "-a", True),
            ("35b Sorg Kengúrunna  Sorrow of the Kangar oo_.jpg", " (Sorrow of the Kangaroo)", "-b", False)
        ]),

        # #51 Small drawings - use 51b (Faces) as thumbnail
        (51, "small-sketches-with-veiga-and-palli", [
            ("51b Faces.jpg", "", "-b", True)
        ]),

        # #52 wow-mom - use 52a as thumbnail, 52b as additional
        (52, "mum_wow_good_boop_1976", [
            ("52a Bum mud.jpg", " (Bum mud)", "-a", True),
            ("52b BUT TUB.jpeg", " (But tub)", "-b", False)
        ]),

        # #54 duld blub - use 54b as thumbnail
        (54, "duld_blub_bum_mud_1976", [
            ("54b 6pund.jpeg", " (6 pund pund 9)", "-b", True)
        ]),

        # #59 Vatnslitamyndir - use 59a as thumbnail, 59b as additional
        (59, "watercolours-early", [
            ("59a Watercolour early work.jpg", " (Early work)", "-a", True),
            ("59b Watercolour.jpg", "", "-b", False)
        ])
    ]

    success_count = 0
    skip_count = 0

    for thumb_num, work_id, files in variants:
        print(f"\n{'='*60}")
        # Convert thumb_num to string for lookup (thumbnail data uses string keys)
        thumb_data = thumb_data_map.get(str(thumb_num))

        if not thumb_data:
            print(f"WARNING: No thumbnail data for #{thumb_num}")
            skip_count += 1
            continue

        # Find work in works.json
        work = None
        for w in works_data['works']:
            if w['id'] == work_id:
                work = w
                break

        if not work:
            print(f"WARNING: Work {work_id} not found in works.json")
            skip_count += 1
            continue

        print(f"Thumbnail #{thumb_num}: {thumb_data.get('title_en', 'N/A')}")
        print(f"-> Work: {work_id}")
        print(f"   {work.get('title', {}).get('en', 'N/A')}")
        print(f"   Current images: {len(work.get('images', []))}")

        # Process all files for this variant
        images_to_add = []
        for filename, caption_suffix, suffix, is_primary in files:
            result = process_variant(work_id, filename, thumb_data, caption_suffix, suffix, is_primary)
            if result:
                images_to_add.append(result)

        if images_to_add:
            # Add all images to work
            for img_data in images_to_add:
                work = add_image_to_work(
                    work,
                    img_data['medium_path'],
                    img_data['thumb_path'],
                    img_data['caption_en'],
                    img_data['caption_is'],
                    img_data['year'],
                    img_data['is_primary']
                )
            print(f"  SUCCESS! Added {len(images_to_add)} image(s)")
            success_count += 1
        else:
            print(f"  SKIPPED: No images processed")
            skip_count += 1

    # Save updated works.json
    if success_count > 0:
        print(f"\n{'='*60}")
        print(f"Saving works.json with {success_count} updated works...")
        save_json(WORKS_JSON, works_data)
        print("Saved!")

    # Summary
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    print(f"Success: {success_count} works updated")
    print(f"Skipped: {skip_count} works")

if __name__ == '__main__':
    main()
