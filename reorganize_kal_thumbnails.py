#!/usr/bin/env python3
"""
Reorganize Kál thumbnails to individual works
- Move 04a to Kál 1 (already there)
- Move 04b to Kál 2
- Add 04c to Kál 3
- Add all to Kál series
"""

import json
from PIL import Image
from pathlib import Path
import shutil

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

def remove_image_from_work(work, image_url_contains):
    """Remove image with URL containing the specified string"""
    if 'images' not in work:
        return work, None

    removed_image = None
    for i, img in enumerate(work['images']):
        if image_url_contains in img['url']:
            removed_image = work['images'].pop(i)
            print(f"    Removed image: {img['url']}")
            break

    return work, removed_image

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

def main():
    print("Reorganize Kál Thumbnails")
    print("="*60)

    # Load data
    print("Loading data...")
    works_data = load_json(WORKS_JSON)
    thumbnail_data_list = load_json(THUMBNAIL_DATA)

    # Create thumbnail lookup map
    thumb_data_map = {t['number']: t for t in thumbnail_data_list}
    thumb_data = thumb_data_map.get("4")  # Kál 1-4 data

    # Find all Kál works
    kal_1 = None
    kal_2 = None
    kal_3 = None
    kal_series = None

    for w in works_data['works']:
        if w['id'] == 'kal-1-1963':
            kal_1 = w
        elif w['id'] == 'kal-2-1964':
            kal_2 = w
        elif w['id'] == 'kal-3-1965':
            kal_3 = w
        elif w['id'] == 'kal_series_1963_66':
            kal_series = w

    if not all([kal_1, kal_2, kal_3, kal_series]):
        print("ERROR: Could not find all Kál works")
        return

    print("\nStep 1: Move 04b from Kál 1 to Kál 2")
    print("-" * 60)

    # Remove 04b from Kál 1
    kal_1, removed_b = remove_image_from_work(kal_1, "book-thumbnail-b")

    if removed_b:
        # Create new images for Kál 2
        source_b = THUMBNAIL_SOURCE / "04b Cabbage Kál2.jpg"
        medium_b, thumb_b = create_resized_images(source_b, "kal-2-1964")

        # Add to Kál 2
        kal_2 = add_image_to_work(
            kal_2, medium_b, thumb_b,
            "Book thumbnail - Kál 2 (Cabbage 2)",
            "Smámynd úr bók - Kál 2",
            "1963", True
        )
        print("    Added to Kál 2")

    print("\nStep 2: Add 04c to Kál 3")
    print("-" * 60)

    source_c = THUMBNAIL_SOURCE / "04c Cabbage Kál3.JPG"
    if source_c.exists():
        medium_c, thumb_c = create_resized_images(source_c, "kal-3-1965")

        kal_3 = add_image_to_work(
            kal_3, medium_c, thumb_c,
            "Book thumbnail - Kál 3 (Cabbage 3)",
            "Smámynd úr bók - Kál 3",
            "1963", True
        )
        print("    Added to Kál 3")
    else:
        print("    ERROR: 04c file not found")

    print("\nStep 3: Add all thumbnails to Kál series")
    print("-" * 60)

    # Add all Kál thumbnails to series work
    for variant, work_id, caption_num in [
        ("04a Cabbage Kál1.jpg", "kal_series_1963_66", "1"),
        ("04b Cabbage Kál2.jpg", "kal_series_1963_66", "2"),
        ("04c Cabbage Kál3.JPG", "kal_series_1963_66", "3")
    ]:
        source = THUMBNAIL_SOURCE / variant
        if source.exists():
            suffix = f"-{caption_num}"
            medium, thumb = create_resized_images(source, work_id, suffix)

            kal_series = add_image_to_work(
                kal_series, medium, thumb,
                f"Book thumbnail - Kál {caption_num} (Cabbage {caption_num})",
                f"Smámynd úr bók - Kál {caption_num}",
                "1963", False  # Add to end, not beginning
            )
            print(f"    Added Kál {caption_num} to series")

    # Save
    print("\n" + "="*60)
    print("Saving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS!")

if __name__ == '__main__':
    main()
