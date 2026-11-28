#!/usr/bin/env python3
"""
Generate thumbnails for Dogs Other images
"""
from pathlib import Path
from PIL import Image

def create_thumbnail(medium_path, thumb_path, target_width=200):
    """Create thumbnail from medium image"""
    print(f"Creating thumbnail for {medium_path.name}...")

    img = Image.open(medium_path)

    # Calculate aspect ratio
    aspect_ratio = img.height / img.width
    target_height = int(target_width * aspect_ratio)

    # Resize image
    img_resized = img.resize((target_width, target_height), Image.Resampling.LANCZOS)

    # Convert to RGB if necessary
    if img_resized.mode == 'RGBA':
        background = Image.new('RGB', img_resized.size, (255, 255, 255))
        background.paste(img_resized, mask=img_resized.split()[3])
        img_resized = background
    elif img_resized.mode != 'RGB':
        img_resized = img_resized.convert('RGB')

    # Ensure thumb directory exists
    thumb_path.parent.mkdir(parents=True, exist_ok=True)

    # Save thumbnail
    img_resized.save(thumb_path, "JPEG", quality=85)
    print(f"  Saved: {thumb_path}")

def main():
    print("Generating thumbnails for Dogs Other images...\n")

    # Dogs Other images
    dogs_other_medium = Path("images/dogs-other-1968/medium")
    dogs_other_thumbs = Path("images/dogs-other-1968/thumbs")

    # Ensure thumbs directory exists
    dogs_other_thumbs.mkdir(parents=True, exist_ok=True)

    # Get all medium images
    medium_images = list(dogs_other_medium.glob("*-medium.jpg"))

    print(f"Found {len(medium_images)} medium images to process\n")

    for medium_img in sorted(medium_images):
        # Create corresponding thumb filename
        thumb_name = medium_img.name.replace("-medium.jpg", "-thumb.jpg")
        thumb_path = dogs_other_thumbs / thumb_name

        # Skip if thumbnail already exists
        if thumb_path.exists():
            print(f"[SKIP] Thumbnail already exists: {thumb_name}")
            continue

        create_thumbnail(medium_img, thumb_path)

    print(f"\nThumbnails generated successfully!")
    print(f"Location: {dogs_other_thumbs}")

if __name__ == "__main__":
    main()
