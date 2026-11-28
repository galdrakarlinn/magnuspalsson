#!/usr/bin/env python3
"""
Process new carburettor open and clutch closed images
"""
import os
from pathlib import Path
from PIL import Image

try:
    from rembg import remove
except ImportError:
    print("ERROR: rembg not installed. Run: pip install rembg pillow")
    exit(1)

def remove_background(input_path, output_path):
    """Remove background and save as PNG"""
    input_path = Path(input_path)
    print(f"Removing background from {input_path.name}...")
    input_image = Image.open(input_path)
    output_image = remove(input_image)
    output_image.save(output_path, "PNG")
    print(f"  Saved: {output_path}")
    return output_image

def create_medium(png_path, medium_path, width=800):
    """Create medium-sized JPG (800px width)"""
    print(f"Creating medium version...")
    img = Image.open(png_path)

    # Calculate new height maintaining aspect ratio
    aspect_ratio = img.height / img.width
    new_height = int(width * aspect_ratio)

    # Resize
    img_resized = img.resize((width, new_height), Image.Resampling.LANCZOS)

    # Convert RGBA to RGB for JPG
    if img_resized.mode == 'RGBA':
        # Create white background
        background = Image.new('RGB', img_resized.size, (255, 255, 255))
        background.paste(img_resized, mask=img_resized.split()[3])  # Use alpha channel as mask
        img_resized = background

    img_resized.save(medium_path, "JPEG", quality=85)
    print(f"  Saved: {medium_path}")

def create_thumbnail(png_path, thumb_path, width=200):
    """Create thumbnail (200px width)"""
    print(f"Creating thumbnail...")
    img = Image.open(png_path)

    # Calculate new height maintaining aspect ratio
    aspect_ratio = img.height / img.width
    new_height = int(width * aspect_ratio)

    # Resize
    img_resized = img.resize((width, new_height), Image.Resampling.LANCZOS)

    # Convert RGBA to RGB for JPG
    if img_resized.mode == 'RGBA':
        background = Image.new('RGB', img_resized.size, (255, 255, 255))
        background.paste(img_resized, mask=img_resized.split()[3])
        img_resized = background

    img_resized.save(thumb_path, "JPEG", quality=85)
    print(f"  Saved: {thumb_path}")

def process_work(work_name, source_file, output_prefix):
    """Process one work image"""
    print(f"\n{'='*60}")
    print(f"Processing {work_name}")
    print(f"{'='*60}")

    work_dir = Path(source_file).parent
    medium_dir = work_dir / "medium"
    thumbs_dir = work_dir / "thumbs"

    # Create directories
    medium_dir.mkdir(exist_ok=True)
    thumbs_dir.mkdir(exist_ok=True)

    # Process
    png_path = work_dir / f"{output_prefix}.png"
    medium_path = medium_dir / f"{output_prefix}-medium.jpg"
    thumb_path = thumbs_dir / f"{output_prefix}-thumb.jpg"

    # Remove background
    remove_background(source_file, png_path)

    # Create versions
    create_medium(png_path, medium_path)
    create_thumbnail(png_path, thumb_path)

    print(f"[OK] {work_name} complete!")

def main():
    print("Processing new book images...\n")

    # Carburettor open
    process_work(
        "Carburettor (Open)",
        "images/bilabok-blondungur-1969/automobile-carburettor-open.jpg",
        "automobile-carburettor-open"
    )

    # Clutch closed
    process_work(
        "Clutch (Closed)",
        "images/bilabok-kupling-1969/automobile-clutch-closed.jpg",
        "automobile-clutch-closed"
    )

    print(f"\n{'='*60}")
    print("All images processed successfully!")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
