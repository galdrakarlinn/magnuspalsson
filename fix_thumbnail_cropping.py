#!/usr/bin/env python3
"""
Fix thumbnail cropping for Clutch and Rim - add padding to prevent cutoff
"""
from pathlib import Path
from PIL import Image

def create_thumbnail_with_padding(png_path, thumb_path, target_width=200):
    """Create thumbnail with padding to ensure object is fully visible"""
    print(f"Creating thumbnail for {png_path.name}...")
    img = Image.open(png_path)

    # Calculate aspect ratio
    aspect_ratio = img.height / img.width
    target_height = int(target_width * aspect_ratio)

    # Add 15% padding to height to prevent cutoff
    padded_height = int(target_height * 1.15)

    # Resize image
    img_resized = img.resize((target_width, target_height), Image.Resampling.LANCZOS)

    # Create new image with padding
    padded_img = Image.new('RGBA', (target_width, padded_height), (255, 255, 255, 0))

    # Paste resized image centered vertically with slight downward offset
    y_offset = (padded_height - target_height) // 2 + int(target_height * 0.05)
    padded_img.paste(img_resized, (0, y_offset), img_resized if img_resized.mode == 'RGBA' else None)

    # Convert to RGB for JPG
    if padded_img.mode == 'RGBA':
        background = Image.new('RGB', padded_img.size, (255, 255, 255))
        background.paste(padded_img, mask=padded_img.split()[3])
        padded_img = background

    padded_img.save(thumb_path, "JPEG", quality=85)
    print(f"  Saved: {thumb_path}")

def main():
    print("Fixing thumbnail cropping for Clutch and Rim...\n")

    # Fix Clutch thumbnail (open version)
    clutch_png = Path("images/bilabok-kupling-1969/medium/automobile-clutch-medium.jpg")
    clutch_thumb = Path("images/bilabok-kupling-1969/thumbs/automobile-clutch-thumb.jpg")
    create_thumbnail_with_padding(clutch_png, clutch_thumb)

    # Fix Clutch closed thumbnail
    clutch_closed_png = Path("images/bilabok-kupling-1969/medium/automobile-clutch-closed-medium.jpg")
    clutch_closed_thumb = Path("images/bilabok-kupling-1969/thumbs/automobile-clutch-closed-thumb.jpg")
    create_thumbnail_with_padding(clutch_closed_png, clutch_closed_thumb)

    # Fix Rim thumbnails
    rim1_png = Path("images/bilabok-felga-1969/medium/automobile-rim-1-medium.jpg")
    rim1_thumb = Path("images/bilabok-felga-1969/thumbs/automobile-rim-1-thumb.jpg")
    create_thumbnail_with_padding(rim1_png, rim1_thumb)

    rim2_png = Path("images/bilabok-felga-1969/medium/automobile-rim-2-medium.jpg")
    rim2_thumb = Path("images/bilabok-felga-1969/thumbs/automobile-rim-2-thumb.jpg")
    create_thumbnail_with_padding(rim2_png, rim2_thumb)

    print("\nThumbnails fixed successfully!")

if __name__ == "__main__":
    main()
