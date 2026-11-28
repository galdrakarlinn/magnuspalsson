#!/usr/bin/env python3
"""
Add thumbnail #71 (Hani krummi) manually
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

def main():
    print("Add Thumbnail #71 - Hani, krummi, hundur, svin")
    print("="*60)

    # Load data
    print("Loading data...")
    works_data = load_json(WORKS_JSON)
    thumbnail_data_list = load_json(THUMBNAIL_DATA)

    # Create thumbnail lookup map
    thumb_data_map = {t['number']: t for t in thumbnail_data_list}

    # Get thumbnail data
    thumb_data = thumb_data_map.get("71")
    if not thumb_data:
        print("ERROR: No thumbnail data for #71")
        return

    # Find work
    work_id = "galleri_gangur_1982"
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

    # Find image file
    image_file = THUMBNAIL_SOURCE / "71 Hani krummi.PNG"
    if not image_file.exists():
        print(f"ERROR: Image file not found: {image_file}")
        return

    print(f"Source: {image_file.name}")

    try:
        # Create resized images
        print("Creating resized versions...")
        medium_path, thumb_path = create_resized_images(image_file, work_id)

        # Add to work
        print("Adding to works.json...")
        work = add_image_to_work(work, medium_path, thumb_path, thumb_data)

        # Save
        print("Saving works.json...")
        save_json(WORKS_JSON, works_data)

        print("SUCCESS!")

    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == '__main__':
    main()
