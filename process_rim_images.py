#!/usr/bin/env python3
"""
Process Rim (hub) images for Automobile Rim work
"""
import json
import os
from pathlib import Path
from rembg import remove
from PIL import Image

# Paths
SOURCE_DIR = Path(r"C:\Users\veiga\Pictures\New Photos 8.11.26 Automobile except door, 2 Dogs")
OUTPUT_DIR = Path(r"c:\Users\veiga\projects\magnuspalsson\images\processed")
IMAGES_DIR = Path(r"c:\Users\veiga\projects\magnuspalsson\images")
WORKS_JSON = Path(r"c:\Users\veiga\projects\magnuspalsson\works.json")

# Selected photos for Rim
SELECTED_PHOTOS = [
    "Automobile hub 1.JPG",
    "Automobile hub 2.JPG"
]

def remove_background(input_path, output_path):
    """Remove background from image"""
    print(f"Processing: {input_path.name}")
    input_image = Image.open(input_path)
    output_image = remove(input_image)
    output_image.save(output_path, "PNG")
    print(f"  Saved to: {output_path}")

def create_web_images(source_png, base_name, work_id):
    """Create medium and thumbnail versions"""
    work_dir = IMAGES_DIR / work_id
    medium_dir = work_dir / "medium"
    thumbs_dir = work_dir / "thumbs"

    medium_dir.mkdir(parents=True, exist_ok=True)
    thumbs_dir.mkdir(parents=True, exist_ok=True)

    img = Image.open(source_png)

    # Medium version
    medium_img = img.copy()
    medium_img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    medium_path = medium_dir / f"{base_name}-medium.jpg"
    if medium_img.mode == 'RGBA':
        background = Image.new('RGB', medium_img.size, (255, 255, 255))
        background.paste(medium_img, mask=medium_img.split()[3])
        medium_img = background
    medium_img.save(medium_path, "JPEG", quality=90)
    print(f"  Created: {medium_path}")

    # Thumbnail
    thumb_img = img.copy()
    thumb_img.thumbnail((200, 200), Image.Resampling.LANCZOS)
    thumb_path = thumbs_dir / f"{base_name}-thumb.jpg"
    if thumb_img.mode == 'RGBA':
        background = Image.new('RGB', thumb_img.size, (255, 255, 255))
        background.paste(thumb_img, mask=thumb_img.split()[3])
        thumb_img = background
    thumb_img.save(thumb_path, "JPEG", quality=85)
    print(f"  Created: {thumb_path}")

    return medium_path.relative_to(IMAGES_DIR.parent), thumb_path.relative_to(IMAGES_DIR.parent)

def main():
    print("Processing Rim images...\n")

    # Create output dir
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Process images
    image_data = []
    for idx, photo_name in enumerate(SELECTED_PHOTOS, 1):
        source_path = SOURCE_DIR / photo_name

        if not source_path.exists():
            print(f"WARNING: {source_path} not found")
            continue

        # Remove background
        png_name = f"automobile-rim-{idx}.png"
        png_path = OUTPUT_DIR / png_name
        remove_background(source_path, png_path)

        # Create web versions
        base_name = f"automobile-rim-{idx}"
        medium_rel, thumb_rel = create_web_images(png_path, base_name, "bilabok-felga-1969")

        image_data.append({
            "url": str(medium_rel).replace('\\', '/'),
            "caption": {
                "en": f"Automobile, Rim - View {idx}",
                "is": f"Bílabók, Felga - Mynd {idx}"
            },
            "thumbnail": str(thumb_rel).replace('\\', '/')
        })

    # Update works.json
    print("\nUpdating works.json...")
    with open(WORKS_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)

    for work in data['works']:
        if work['id'] == 'bilabok_felga_1969':
            print(f"  Updating {work['title']['en']}")
            work['images'] = image_data
            work['mediaStatus'] = 'has images'
            break

    with open(WORKS_JSON, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\nAll done!")

if __name__ == "__main__":
    main()
