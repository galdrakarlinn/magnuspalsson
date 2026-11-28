#!/usr/bin/env python3
"""
Process images and update works.json for Automobile Battery and Dogs Other
"""
import json
import os
from pathlib import Path
from PIL import Image

# Paths
PROCESSED_DIR = Path(r"c:\Users\veiga\projects\magnuspalsson\images\processed")
IMAGES_DIR = Path(r"c:\Users\veiga\projects\magnuspalsson\images")
WORKS_JSON = Path(r"c:\Users\veiga\projects\magnuspalsson\works.json")

# Image mappings
AUTOMOBILE_IMAGES = [
    ("Automobile_clutch_1.png", "automobile-battery-clutch"),
    ("Automobile_carburettor_2.png", "automobile-battery-carburettor")
]

DOGS_IMAGES = [
    ("dog_with_jacket_2.png", "dogs-other-jacket"),
    ("dog_with_shirt_3.png", "dogs-other-shirt")
]

def create_directory_structure(work_id):
    """Create medium and thumbs directories for a work"""
    work_dir = IMAGES_DIR / work_id
    medium_dir = work_dir / "medium"
    thumbs_dir = work_dir / "thumbs"

    medium_dir.mkdir(parents=True, exist_ok=True)
    thumbs_dir.mkdir(parents=True, exist_ok=True)

    return medium_dir, thumbs_dir

def process_image(input_path, output_base_name, medium_dir, thumbs_dir):
    """Process image: create medium and thumbnail versions"""
    print(f"Processing: {input_path.name}")

    img = Image.open(input_path)

    # Create medium version (max 800px on longest side)
    medium_img = img.copy()
    medium_img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_path = medium_dir / f"{output_base_name}-medium.jpg"
    # Convert RGBA to RGB for JPG
    if medium_img.mode == 'RGBA':
        # Create white background
        background = Image.new('RGB', medium_img.size, (255, 255, 255))
        background.paste(medium_img, mask=medium_img.split()[3])  # Use alpha channel as mask
        medium_img = background
    medium_img.save(medium_path, "JPEG", quality=90)
    print(f"  Created: {medium_path}")

    # Create thumbnail (max 200px on longest side)
    thumb_img = img.copy()
    thumb_img.thumbnail((200, 200), Image.Resampling.LANCZOS)
    thumb_path = thumbs_dir / f"{output_base_name}-thumb.jpg"
    if thumb_img.mode == 'RGBA':
        background = Image.new('RGB', thumb_img.size, (255, 255, 255))
        background.paste(thumb_img, mask=thumb_img.split()[3])
        thumb_img = background
    thumb_img.save(thumb_path, "JPEG", quality=85)
    print(f"  Created: {thumb_path}")

    return medium_path.relative_to(IMAGES_DIR.parent), thumb_path.relative_to(IMAGES_DIR.parent)

def update_works_json(automobile_images, dogs_images):
    """Update works.json with new images"""
    print("\nUpdating works.json...")

    # Read works.json
    with open(WORKS_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Find and update Automobile Battery work
    for work in data['works']:
        if work['id'] == 'bilabok_rafgeymir_1969':
            print(f"Found Automobile Battery work: {work['title']['en']}")
            work['images'] = automobile_images
            work['mediaStatus'] = 'has images'
            print(f"  Updated with {len(automobile_images)} images")

        elif work['id'] == 'hundur_adrir_1971':
            print(f"Found Dogs Other work: {work['title']['en']}")
            work['images'] = dogs_images
            work['mediaStatus'] = 'has images'
            print(f"  Updated with {len(dogs_images)} images")

    # Write updated works.json
    with open(WORKS_JSON, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\nworks.json updated successfully!")

def main():
    print("Processing images for Automobile Battery and Dogs Other...\n")

    # Process Automobile Battery images
    print("=== Automobile Battery ===")
    medium_dir, thumbs_dir = create_directory_structure("bilabok-rafgeymir-1969")
    automobile_image_data = []

    for idx, (source_file, base_name) in enumerate(AUTOMOBILE_IMAGES, 1):
        source_path = PROCESSED_DIR / source_file
        if source_path.exists():
            medium_rel, thumb_rel = process_image(source_path, base_name, medium_dir, thumbs_dir)

            # Determine caption based on file
            if 'clutch' in base_name:
                caption_en = "Automobile, Battery - Clutch"
                caption_is = "Bílabók, Rafgeymir - Kúpling"
            else:
                caption_en = "Automobile, Battery - Carburettor"
                caption_is = "Bílabók, Rafgeymir - Kolefnisbrennari"

            automobile_image_data.append({
                "url": str(medium_rel).replace('\\', '/'),
                "caption": {
                    "en": caption_en,
                    "is": caption_is
                },
                "thumbnail": str(thumb_rel).replace('\\', '/')
            })
        else:
            print(f"WARNING: Source file not found: {source_path}")

    # Process Dogs Other images
    print("\n=== Dogs Other ===")
    medium_dir, thumbs_dir = create_directory_structure("hundur-adrir-1971")
    dogs_image_data = []

    for idx, (source_file, base_name) in enumerate(DOGS_IMAGES, 1):
        source_path = PROCESSED_DIR / source_file
        if source_path.exists():
            medium_rel, thumb_rel = process_image(source_path, base_name, medium_dir, thumbs_dir)

            # Determine caption based on file
            if 'jacket' in base_name:
                caption_en = "Dogs Other - Dog with Jacket"
                caption_is = "Hundur aðrir - Hundur með jakka"
            else:
                caption_en = "Dogs Other - Dog with Shirt"
                caption_is = "Hundur aðrir - Hundur með skyrtu"

            dogs_image_data.append({
                "url": str(medium_rel).replace('\\', '/'),
                "caption": {
                    "en": caption_en,
                    "is": caption_is
                },
                "thumbnail": str(thumb_rel).replace('\\', '/')
            })
        else:
            print(f"WARNING: Source file not found: {source_path}")

    # Update works.json
    update_works_json(automobile_image_data, dogs_image_data)

    print("\n✓ All done!")

if __name__ == "__main__":
    main()
