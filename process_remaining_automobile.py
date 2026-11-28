#!/usr/bin/env python3
"""
Process remaining Automobile images: Battery, Numberplate, Tyre
"""
import json
from pathlib import Path
from rembg import remove
from PIL import Image

# Paths
SOURCE_DIR = Path(r"C:\Users\veiga\Pictures\New Photos 8.11.26 Automobile except door, 2 Dogs")
OUTPUT_DIR = Path(r"c:\Users\veiga\projects\magnuspalsson\images\processed")
IMAGES_DIR = Path(r"c:\Users\veiga\projects\magnuspalsson\images")
WORKS_JSON = Path(r"c:\Users\veiga\projects\magnuspalsson\works.json")

# Selected photos for each work
WORKS = [
    {
        "work_id": "bilabok_rafgeymir_1969",
        "work_folder": "bilabok-rafgeymir-1969",
        "title_en": "Automobile, Battery",
        "title_is": "Bílabók, Rafgeymir",
        "base_name": "automobile-battery",
        "photos": [
            "Automobile battery I 1.JPG",
            "Automobile battery II 2.JPG"
        ]
    },
    {
        "work_id": "bilabok_numeraplata_1969",
        "work_folder": "bilabok-numeraplata-1969",
        "title_en": "Automobile, Numberplate",
        "title_is": "Bílabók, Númeraplata",
        "base_name": "automobile-numberplate",
        "photos": [
            "Automobile number plate 2.JPG",
            "Automobile number plate 3.JPG"
        ]
    },
    {
        "work_id": "bilabok_dekk_1969",
        "work_folder": "bilabok-dekk-1969",
        "title_en": "Automobile, Tyre",
        "title_is": "Bílabók, Dekk",
        "base_name": "automobile-tyre",
        "photos": [
            "Automobile tyre 2.JPG",
            "Automobile tyre 1.JPG"
        ]
    }
]

def remove_background(input_path, output_path):
    """Remove background from image"""
    print(f"  Processing: {input_path.name}")
    input_image = Image.open(input_path)
    output_image = remove(input_image)
    output_image.save(output_path, "PNG")

def create_web_images(source_png, base_name, work_folder):
    """Create medium and thumbnail versions"""
    work_dir = IMAGES_DIR / work_folder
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

    # Thumbnail
    thumb_img = img.copy()
    thumb_img.thumbnail((200, 200), Image.Resampling.LANCZOS)
    thumb_path = thumbs_dir / f"{base_name}-thumb.jpg"
    if thumb_img.mode == 'RGBA':
        background = Image.new('RGB', thumb_img.size, (255, 255, 255))
        background.paste(thumb_img, mask=thumb_img.split()[3])
        thumb_img = background
    thumb_img.save(thumb_path, "JPEG", quality=85)

    return medium_path.relative_to(IMAGES_DIR.parent), thumb_path.relative_to(IMAGES_DIR.parent)

def main():
    print("Processing remaining Automobile images...\n")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Process each work
    all_work_images = {}

    for work in WORKS:
        print(f"=== {work['title_en']} ===")
        image_data = []

        for idx, photo_name in enumerate(work['photos'], 1):
            source_path = SOURCE_DIR / photo_name

            if not source_path.exists():
                print(f"  WARNING: {source_path} not found")
                continue

            # Remove background
            png_name = f"{work['base_name']}-{idx}.png"
            png_path = OUTPUT_DIR / png_name
            remove_background(source_path, png_path)

            # Create web versions
            base_name = f"{work['base_name']}-{idx}"
            medium_rel, thumb_rel = create_web_images(png_path, base_name, work['work_folder'])

            image_data.append({
                "url": str(medium_rel).replace('\\', '/'),
                "caption": {
                    "en": f"{work['title_en']} - View {idx}",
                    "is": f"{work['title_is']} - Mynd {idx}"
                },
                "thumbnail": str(thumb_rel).replace('\\', '/')
            })

        all_work_images[work['work_id']] = image_data
        print()

    # Update works.json
    print("Updating works.json...")
    with open(WORKS_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)

    for work in data['works']:
        if work['id'] in all_work_images:
            work['images'] = all_work_images[work['id']]
            work['mediaStatus'] = 'has images'
            print(f"  Updated {work['title']['en']}")

    with open(WORKS_JSON, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\nAll done! Processed 3 works with 6 images total.")

if __name__ == "__main__":
    main()
