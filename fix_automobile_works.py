#!/usr/bin/env python3
"""
Fix Automobile works - move images to correct individual work folders
"""
import json
import shutil
from pathlib import Path

# Paths
IMAGES_DIR = Path(r"c:\Users\veiga\projects\magnuspalsson\images")
WORKS_JSON = Path(r"c:\Users\veiga\projects\magnuspalsson\works.json")

# Current wrong location
WRONG_DIR = IMAGES_DIR / "bilabok-rafgeymir-1969"

# Correct mappings
MOVES = [
    {
        "from_base": "automobile-battery-clutch",
        "to_work_id": "bilabok-kupling-1969",
        "to_base": "automobile-clutch",
        "work_id": "bilabok_kupling_1969",
        "caption_en": "Automobile, Clutch",
        "caption_is": "Bílabók, Kúpling"
    },
    {
        "from_base": "automobile-battery-carburettor",
        "to_work_id": "bilabok-blondungur-1969",
        "to_base": "automobile-carburettor",
        "work_id": "bilabok_blondungur_1969",
        "caption_en": "Automobile, Carburettor",
        "caption_is": "Bílabók, Blöndungur"
    }
]

def create_directory_structure(work_id):
    """Create medium and thumbs directories for a work"""
    work_dir = IMAGES_DIR / work_id
    medium_dir = work_dir / "medium"
    thumbs_dir = work_dir / "thumbs"

    medium_dir.mkdir(parents=True, exist_ok=True)
    thumbs_dir.mkdir(parents=True, exist_ok=True)

    return medium_dir, thumbs_dir

def move_images():
    """Move images from wrong location to correct locations"""
    print("Moving images to correct work folders...\n")

    for move in MOVES:
        print(f"=== {move['caption_en']} ===")

        # Create target directories
        medium_dir, thumbs_dir = create_directory_structure(move['to_work_id'])

        # Move medium image
        old_medium = WRONG_DIR / "medium" / f"{move['from_base']}-medium.jpg"
        new_medium = medium_dir / f"{move['to_base']}-medium.jpg"

        if old_medium.exists():
            shutil.move(str(old_medium), str(new_medium))
            print(f"  Moved: {new_medium.relative_to(IMAGES_DIR.parent)}")
        else:
            print(f"  WARNING: Source not found: {old_medium}")

        # Move thumbnail
        old_thumb = WRONG_DIR / "thumbs" / f"{move['from_base']}-thumb.jpg"
        new_thumb = thumbs_dir / f"{move['to_base']}-thumb.jpg"

        if old_thumb.exists():
            shutil.move(str(old_thumb), str(new_thumb))
            print(f"  Moved: {new_thumb.relative_to(IMAGES_DIR.parent)}")
        else:
            print(f"  WARNING: Source not found: {old_thumb}")

    # Try to remove old empty directories
    try:
        if WRONG_DIR.exists():
            for subdir in ['medium', 'thumbs']:
                subdir_path = WRONG_DIR / subdir
                if subdir_path.exists() and not any(subdir_path.iterdir()):
                    subdir_path.rmdir()
                    print(f"  Removed empty: {subdir_path.relative_to(IMAGES_DIR.parent)}")
            if not any(WRONG_DIR.iterdir()):
                WRONG_DIR.rmdir()
                print(f"  Removed empty: {WRONG_DIR.relative_to(IMAGES_DIR.parent)}")
    except Exception as e:
        print(f"  Note: Could not clean up old directory: {e}")

def update_works_json():
    """Update works.json with correct image locations"""
    print("\n\nUpdating works.json...")

    # Read works.json
    with open(WORKS_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Update each work
    for work in data['works']:
        # Clear Battery work (should have no images)
        if work['id'] == 'bilabok_rafgeymir_1969':
            print(f"  Clearing {work['title']['en']}")
            work['images'] = []
            work['mediaStatus'] = 'needs images'

        # Update Clutch work
        elif work['id'] == 'bilabok_kupling_1969':
            move = MOVES[0]
            print(f"  Updating {work['title']['en']}")
            work['images'] = [{
                "url": f"images/{move['to_work_id']}/medium/{move['to_base']}-medium.jpg",
                "caption": {
                    "en": move['caption_en'],
                    "is": move['caption_is']
                },
                "thumbnail": f"images/{move['to_work_id']}/thumbs/{move['to_base']}-thumb.jpg"
            }]
            work['mediaStatus'] = 'has images'

        # Update Carburettor work
        elif work['id'] == 'bilabok_blondungur_1969':
            move = MOVES[1]
            print(f"  Updating {work['title']['en']}")
            work['images'] = [{
                "url": f"images/{move['to_work_id']}/medium/{move['to_base']}-medium.jpg",
                "caption": {
                    "en": move['caption_en'],
                    "is": move['caption_is']
                },
                "thumbnail": f"images/{move['to_work_id']}/thumbs/{move['to_base']}-thumb.jpg"
            }]
            work['mediaStatus'] = 'has images'

    # Write updated works.json
    with open(WORKS_JSON, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\nworks.json updated successfully!")

def main():
    print("Fixing Automobile work image locations...\n")
    move_images()
    update_works_json()
    print("\nAll done! Each Automobile part now has its own work entry.")

if __name__ == "__main__":
    main()
