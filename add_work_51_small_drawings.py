#!/usr/bin/env python3
"""
Create work #51 Small drawings (Litlar myndir) 1976
Add all 5 images: 51a (PDF), 51b, 51c (PDF), 51d, 51e
Note: PDFs will need special handling - for now we'll skip them
"""

import json
from pathlib import Path
from PIL import Image

PROJECT_DIR = Path(__file__).parent
THUMBNAIL_SOURCE = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\Thumbnail images 10.10.26 updated 15.11.26")
IMAGES_DIR = PROJECT_DIR / "images"
WORKS_JSON = PROJECT_DIR / "works.json"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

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

def main():
    print("Create Work #51 - Small drawings (Litlar myndir) 1976")
    print("="*80)

    # Load works
    works_data = load_json(WORKS_JSON)

    # Create work object
    work_id = "small-drawings-1976"

    work = {
        "id": work_id,
        "title": {
            "en": "Small drawings",
            "is": "Litlar myndir"
        },
        "year": 1976,
        "dimensions": "8 x 12, 11 x 8.5 cm",
        "description": {
            "en": "A collection of small drawings including animals, faces, lighthouses, and everyday scenes.",
            "is": "Safn lítilla teikninga þar á meðal af dýrum, andlitum, vitum og daglegu lífi."
        },
        "images": [],
        "tags": ["book-thumbnail-added"],
        "category": ["drawing"],
        "materials": {
            "en": ["Ink", "Paper"],
            "is": ["Blek", "Pappír"]
        },
        "medium": {
            "en": ["Ink", "Paper"],
            "is": ["Blek", "Pappír"]
        },
        "searchText": "small drawings litlar myndir 1976 book thumbnail #51 added"
    }

    print(f"\nCreated work: {work_id}")
    print(f"  Title: {work['title']['en']} / {work['title']['is']}")
    print(f"  Year: {work['year']}")

    # Find all 5 image files
    image_files = {
        '51a': THUMBNAIL_SOURCE / "51a Small drawings of animals.pdf",
        '51b': THUMBNAIL_SOURCE / "51b Faces.jpg",
        '51c': THUMBNAIL_SOURCE / "51c Lighthouses.pdf",
        '51d': THUMBNAIL_SOURCE / "51d Waiting for the bus.JPG",
        '51e': THUMBNAIL_SOURCE / "51e Telephone.jpg"
    }

    # Captions for each image
    captions = {
        '51a': {"en": "Small drawings of animals", "is": "Litlar teikningar af dýrum"},
        '51b': {"en": "Faces", "is": "Andlit"},
        '51c': {"en": "Lighthouses", "is": "Vitar"},
        '51d': {"en": "Waiting for the bus", "is": "Að bíða eftir strætó"},
        '51e': {"en": "Telephone", "is": "Sími"}
    }

    print(f"\nProcessing images...")
    added_count = 0

    for key, source_path in image_files.items():
        if not source_path.exists():
            print(f"  ERROR: {key} not found: {source_path.name}")
            continue

        # Skip PDFs for now (we can't process them with PIL)
        if source_path.suffix.lower() == '.pdf':
            print(f"  SKIPPED: {key} {source_path.name} (PDF - needs manual handling)")
            continue

        print(f"  Processing {key}: {source_path.name}")

        try:
            # Create resized images
            suffix = f"-{key}"
            medium_path, thumb_path = create_resized_images(source_path, work_id, suffix)

            # Add to work
            rel_medium = str(medium_path.relative_to(PROJECT_DIR)).replace('\\', '/')
            rel_thumb = str(thumb_path.relative_to(PROJECT_DIR)).replace('\\', '/')

            image_entry = {
                "url": rel_medium,
                "caption": captions[key],
                "thumbnail": rel_thumb,
                "photographer": "Book publication",
                "year": "1976"
            }

            work['images'].append(image_entry)
            added_count += 1
            print(f"    Added: {medium_path.name}")

        except Exception as e:
            print(f"    ERROR: {e}")

    # Add work to works array
    works_data['works'].append(work)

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
    print(f"Created work: {work_id}")
    print(f"Added {added_count} images (51b, 51d, 51e)")
    print(f"Skipped 2 PDF files (51a, 51c) - need manual handling")
    print()
    print("Total works now:", len(works_data['works']))
    print()
    print("NOTE: PDFs (51a and 51c) need to be converted to images manually")

if __name__ == '__main__':
    main()
