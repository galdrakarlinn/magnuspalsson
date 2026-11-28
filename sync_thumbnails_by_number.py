#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Use thumbnail_number to sync images and titles from source files
"""

import json
import re
import sys
from pathlib import Path
from PIL import Image
from docx import Document

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"
THUMBNAIL_SOURCE = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\Thumbnail images 10.10.26 updated 15.11.26")
IMAGES_DIR = PROJECT_DIR / "images"
DOCX_IS = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_IS_v7_21.11.2026.docx")
DOCX_EN = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_EN_v7. 21.11.2026 .docx")

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def parse_docx_thumbnails(docx_path, language='IS'):
    """Parse thumbnail entries from DOCX file"""
    if not docx_path.exists():
        print(f"ERROR: File not found: {docx_path}")
        return {}

    doc = Document(docx_path)
    thumbnails = {}

    # Pattern to match thumbnail numbers (must be followed by title text, not dimensions)
    # This ensures we don't match:
    # - "25 x 25 x 7 cm" as entry #25 (number followed by x)
    # - "1. 230 x 270 cm" as entry #1 (number followed by another number)
    # Must be followed by a letter (start of title), but NOT 'x'/'X' (dimensions)
    # Exclude x/X from both uppercase and lowercase ranges
    number_pattern = re.compile(r'^#?(\d+)[\.\s\)]+(?=[A-WYZa-wy-zÁ-Þá-þ])')

    current_number = None
    current_title = None

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        match = number_pattern.match(text)
        if match:
            current_number = match.group(1)
            # Only use the FIRST match for each number (don't overwrite)
            if current_number not in thumbnails:
                current_title = number_pattern.sub('', text).strip()
                thumbnails[current_number] = current_title

    return thumbnails

def find_thumbnail_images(thumb_num):
    """Find all image files for a thumbnail number (including a, b, c variants)"""
    images = []

    # Regex pattern: exact number match (with optional leading zero), optional letter, then space or dot
    # e.g., "5 ", "05 ", "5a ", "51 ", "51b " but NOT "50 " or "150 "
    # For single digits, also match with leading zero
    if len(thumb_num) == 1:
        pattern = re.compile(rf'^0?{thumb_num}([a-e])?[\s\.].*\.(jpg|JPG|jpeg|JPEG|png|PNG|tif|tiff|TIF|TIFF)$')
    else:
        pattern = re.compile(rf'^{thumb_num}([a-e])?[\s\.].*\.(jpg|JPG|jpeg|JPEG|png|PNG|tif|tiff|TIF|TIFF)$')

    for img in THUMBNAIL_SOURCE.iterdir():
        if pattern.match(img.name):
            images.append(img)

    return sorted(images)

def create_resized_images(source_path, work_id, suffix=''):
    """Create medium and thumbnail versions"""
    work_dir = IMAGES_DIR / work_id
    medium_dir = work_dir / "medium"
    thumb_dir = work_dir / "thumbs"

    medium_dir.mkdir(parents=True, exist_ok=True)
    thumb_dir.mkdir(parents=True, exist_ok=True)

    ext = source_path.suffix
    base_name = f"{work_id}-book-thumbnail{suffix}"
    medium_path = medium_dir / f"{base_name}-medium{ext}"
    thumb_path = thumb_dir / f"{base_name}-thumb{ext}"

    # Skip if already exists
    if medium_path.exists() and thumb_path.exists():
        return medium_path, thumb_path

    img = Image.open(source_path)

    # Medium (800px)
    medium_img = img.copy()
    medium_img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_img.save(medium_path, quality=90, optimize=True)

    # Thumbnail (200px)
    thumb_img = img.copy()
    thumb_img.thumbnail((200, 200), Image.Resampling.LANCZOS)
    thumb_img.save(thumb_path, quality=85, optimize=True)

    return medium_path, thumb_path

def has_thumbnail_image(work, thumb_num):
    """Check if work already has a thumbnail image for this number"""
    for img in work.get('images', []):
        caption = img.get('caption', {}).get('en', '')
        if f'#{thumb_num}' in caption or f'Book thumbnail #{thumb_num}' in caption:
            return True
    return False

def main():
    print("Sync Thumbnails by Number")
    print("="*80)

    # Parse DOCX files
    print("\nParsing DOCX files...")
    thumbnails_is = parse_docx_thumbnails(DOCX_IS, 'IS')
    thumbnails_en = parse_docx_thumbnails(DOCX_EN, 'EN')
    print(f"  Icelandic: {len(thumbnails_is)} entries")
    print(f"  English: {len(thumbnails_en)} entries")

    # Load works
    print("\nLoading works.json...")
    works_data = load_json(WORKS_JSON)
    print(f"  Found {len(works_data['works'])} works")

    # Process works with thumbnail_number
    print("\n" + "="*80)
    print("SYNCING THUMBNAILS")
    print("="*80)

    works_with_thumb_num = sum(1 for w in works_data['works'] if 'thumbnail_number' in w)
    print(f"Works with thumbnail_number: {works_with_thumb_num}/{len(works_data['works'])}")
    print()

    images_added = 0
    images_skipped = 0
    images_not_found = 0

    for idx, work in enumerate(works_data['works']):
        thumb_num = work.get('thumbnail_number')

        if not thumb_num:
            continue

        work_id = work['id']
        work_title = work.get('title', {}).get('en', '')

        print(f"\n#{thumb_num}: {work_id}")
        print(f"  Title: {work_title}")

        # Find thumbnail images
        image_files = find_thumbnail_images(thumb_num)

        if not image_files:
            print(f"  WARNING: No thumbnail images found")
            images_not_found += 1
            continue

        print(f"  Found {len(image_files)} image(s)")

        # Check if already has thumbnail
        if has_thumbnail_image(work, thumb_num):
            print(f"  SKIP: Already has thumbnail #{thumb_num}")
            images_skipped += 1
            continue

        # Add images
        for img_idx, img_file in enumerate(image_files):
            suffix = '' if img_idx == 0 and len(image_files) == 1 else f'-{chr(97 + img_idx)}'

            try:
                # Create resized images
                medium_path, thumb_path = create_resized_images(img_file, work_id, suffix)

                # Add to work
                rel_medium = str(medium_path.relative_to(PROJECT_DIR)).replace('\\', '/')
                rel_thumb = str(thumb_path.relative_to(PROJECT_DIR)).replace('\\', '/')

                # Get title from DOCX
                title_en = thumbnails_en.get(thumb_num, work_title)
                title_is = thumbnails_is.get(thumb_num, work.get('title', {}).get('is', ''))

                image_entry = {
                    "url": rel_medium,
                    "caption": {
                        "en": f"Book thumbnail #{thumb_num}" + (suffix if suffix else ''),
                        "is": f"Smámynd úr bók #{thumb_num}" + (suffix if suffix else '')
                    },
                    "thumbnail": rel_thumb,
                    "photographer": "Book publication",
                    "year": str(work.get('year', ''))
                }

                # Insert at beginning if no images, otherwise append
                if not work.get('images'):
                    work['images'] = [image_entry]
                else:
                    work['images'].insert(0, image_entry)

                # Add book-thumbnail-added tag
                if 'tags' not in work:
                    work['tags'] = []
                if 'book-thumbnail-added' not in work['tags']:
                    work['tags'].append('book-thumbnail-added')

                works_data['works'][idx] = work
                images_added += 1
                print(f"  ADDED: {img_file.name} -> {medium_path.name}")

            except Exception as e:
                print(f"  ERROR: {e}")

    # Save
    print("\n" + "="*80)
    print("Saving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS!")
    print()

    # Summary
    print("="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Works processed: {works_with_thumb_num}")
    print(f"Images added: {images_added}")
    print(f"Images skipped (already exist): {images_skipped}")
    print(f"Images not found: {images_not_found}")

if __name__ == '__main__':
    main()
