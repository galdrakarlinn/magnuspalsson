#!/usr/bin/env python3
"""
Convert PDF files (51a, 51c) to images and add to Small drawings work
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

def convert_pdf_to_jpg(pdf_path):
    """Convert PDF to JPG using PyMuPDF"""
    try:
        import pymupdf

        # Open PDF
        doc = pymupdf.open(pdf_path)

        # Get first page
        page = doc[0]

        # Render page to image at high resolution
        mat = pymupdf.Matrix(300/72, 300/72)  # 300 DPI
        pix = page.get_pixmap(matrix=mat)

        # Save as JPG (PyMuPDF saves with default quality)
        jpg_path = pdf_path.with_suffix('.jpg')
        pix.save(str(jpg_path))

        doc.close()

        return jpg_path

    except ImportError:
        print("  ERROR: PyMuPDF not installed.")
        return None
    except Exception as e:
        print(f"  ERROR converting PDF: {e}")
        return None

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
    print("Convert PDFs (51a, 51c) to Images")
    print("="*80)

    # Load works
    works_data = load_json(WORKS_JSON)

    # Find the work
    work_id = "small-drawings-1976"
    work_idx = None

    for idx, work in enumerate(works_data['works']):
        if work['id'] == work_id:
            work_idx = idx
            break

    if work_idx is None:
        print(f"ERROR: Work {work_id} not found!")
        return

    print(f"Found work: {work_id}")
    print(f"  Current images: {len(works_data['works'][work_idx]['images'])}")

    # PDF files to convert
    pdf_files = {
        '51a': {
            'path': THUMBNAIL_SOURCE / "51a Small drawings of animals.pdf",
            'caption': {"en": "Small drawings of animals", "is": "Litlar teikningar af dýrum"}
        },
        '51c': {
            'path': THUMBNAIL_SOURCE / "51c Lighthouses.pdf",
            'caption': {"en": "Lighthouses", "is": "Vitar"}
        }
    }

    added_count = 0

    for key, info in pdf_files.items():
        pdf_path = info['path']

        if not pdf_path.exists():
            print(f"\n{key}: ERROR - File not found: {pdf_path.name}")
            continue

        print(f"\n{key}: Converting {pdf_path.name}...")

        # Convert PDF to JPG
        jpg_path = convert_pdf_to_jpg(pdf_path)

        if not jpg_path:
            print(f"  Failed to convert PDF. Skipping.")
            continue

        print(f"  Converted to: {jpg_path.name}")

        try:
            # Create resized images
            suffix = f"-{key}"
            medium_path, thumb_path = create_resized_images(jpg_path, work_id, suffix)

            # Add to work
            rel_medium = str(medium_path.relative_to(PROJECT_DIR)).replace('\\', '/')
            rel_thumb = str(thumb_path.relative_to(PROJECT_DIR)).replace('\\', '/')

            image_entry = {
                "url": rel_medium,
                "caption": info['caption'],
                "thumbnail": rel_thumb,
                "photographer": "Book publication",
                "year": "1976"
            }

            works_data['works'][work_idx]['images'].append(image_entry)
            added_count += 1
            print(f"  Added to work: {medium_path.name}")

        except Exception as e:
            print(f"  ERROR: {e}")

    # Save
    if added_count > 0:
        print("\n" + "="*80)
        print("Saving works.json...")
        save_json(WORKS_JSON, works_data)
        print("SUCCESS!")
        print()

    # Summary
    print("="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Converted and added {added_count} PDF images")
    print(f"Work {work_id} now has {len(works_data['works'][work_idx]['images'])} images total")

if __name__ == '__main__':
    main()
