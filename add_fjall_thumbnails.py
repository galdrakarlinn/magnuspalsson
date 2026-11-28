#!/usr/bin/env python3
"""
Add Fjöll (Mountains) thumbnails
- 29b as primary thumbnail
- 29a and 29c as additional images
"""

import json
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

def main():
    print("Add Fjöll (Mountains) Thumbnails")
    print("="*60)

    # Load data
    print("Loading data...")
    works_data = load_json(WORKS_JSON)
    thumbnail_data_list = load_json(THUMBNAIL_DATA)

    # Create thumbnail lookup map
    thumb_data_map = {t['number']: t for t in thumbnail_data_list}
    thumb_data = thumb_data_map.get("29")

    if not thumb_data:
        print("ERROR: No thumbnail data for #29")
        return

    # Find work
    work_id = "fjall_ceramic_pieces_1969_71"
    work = None
    for w in works_data['works']:
        if w['id'] == work_id:
            work = w
            break

    if not work:
        print(f"ERROR: Work {work_id} not found")
        return

    print(f"Work: {work.get('title', {}).get('en', 'N/A')}")
    print(f"Current images: {len(work.get('images', []))}")

    # Define variants: (filename, caption, suffix, is_primary)
    variants = [
        ("29b Vinstri handargrip.jpg", "Vinstri handargrip (Left hand grip)", "Vinstri handargrip", "-b", True),
        ("29a Mountains. Fjall.jpg", "Mountains / Fjöll", "Fjöll", "-a", False),
        ("29c Fjall.JPG", "Fjall (Mountain)", "Fjall", "-c", False)
    ]

    # Process each variant
    for filename, caption_en, caption_is, suffix, is_primary in variants:
        source = THUMBNAIL_SOURCE / filename
        if not source.exists():
            print(f"WARNING: {filename} not found")
            continue

        print(f"\nProcessing {filename}...")
        medium, thumb = create_resized_images(source, work_id, suffix)

        work = add_image_to_work(
            work, medium, thumb,
            f"Book thumbnail - {caption_en}",
            f"Smámynd úr bók - {caption_is}",
            "1969", is_primary
        )
        print(f"  Added: {caption_en}")

    # Save
    print("\n" + "="*60)
    print("Saving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS!")
    print(f"\nAdded 3 images to {work_id}")

if __name__ == '__main__':
    main()
