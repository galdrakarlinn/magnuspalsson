import json
import shutil
from pathlib import Path

# Paths
project_root = Path(r"c:\Users\veiga\projects\magnuspalsson")
downloads_dogs = Path(r"C:\Users\veiga\Downloads\Dogs others, no straw")
hundur_adrir_folder = project_root / "images" / "hundur-adrir-1971"
works_json = project_root / 'works.json'

# Ensure directories exist
(hundur_adrir_folder / "medium").mkdir(parents=True, exist_ok=True)
(hundur_adrir_folder / "thumbs").mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("STEP 1: Copy Arason dog images")
print("=" * 60)

# Map of source files to their destination names
arason_dogs = [
    {
        "source": "Hundar3_1 P Arason RS 2018.jpg",
        "dest": "dog-p-arason-01-medium.jpg",
        "caption_en": "Dog with cloth (Pétur Arason collection)",
        "caption_is": "Hundur með klút (safn Péturs Arasonar)"
    },
    {
        "source": "Hundar3_2 P Arason RS 2018.jpg",
        "dest": "dog-p-arason-02-medium.jpg",
        "caption_en": "Dog with cloth (Pétur Arason collection)",
        "caption_is": "Hundur með klút (safn Péturs Arasonar)"
    },
    {
        "source": "Hundur 3 cloth owned now by P Arason.jpg",
        "dest": "dog-p-arason-03-medium.jpg",
        "caption_en": "Dog with cloth (Pétur Arason collection)",
        "caption_is": "Hundur með klút (safn Péturs Arasonar)"
    }
]

copied = 0
for dog_info in arason_dogs:
    source_path = downloads_dogs / dog_info["source"]
    dest_path = hundur_adrir_folder / "medium" / dog_info["dest"]

    if dest_path.exists():
        print(f"[SKIP] Already exists: {dog_info['dest']}")
        continue

    if not source_path.exists():
        print(f"[ERROR] Not found: {dog_info['source']}")
        continue

    try:
        shutil.copy2(source_path, dest_path)
        print(f"[OK] Copied: {dog_info['source']} -> {dog_info['dest']}")
        copied += 1
    except Exception as e:
        print(f"[ERROR] Failed to copy {dog_info['source']}: {e}")

print(f"\nCopied {copied} Arason dog images")

print("\n" + "=" * 60)
print("STEP 2: Generate thumbnails for Arason dogs")
print("=" * 60)

try:
    from PIL import Image

    for dog_info in arason_dogs:
        medium_path = hundur_adrir_folder / "medium" / dog_info["dest"]
        thumb_name = dog_info["dest"].replace("-medium.jpg", "-thumb.jpg")
        thumb_path = hundur_adrir_folder / "thumbs" / thumb_name

        if not medium_path.exists():
            print(f"[SKIP] Medium not found: {dog_info['dest']}")
            continue

        if thumb_path.exists():
            print(f"[SKIP] Thumbnail exists: {thumb_name}")
            continue

        # Create thumbnail
        img = Image.open(medium_path)
        aspect_ratio = img.height / img.width
        target_width = 200
        target_height = int(target_width * aspect_ratio)
        img_resized = img.resize((target_width, target_height), Image.Resampling.LANCZOS)

        # Convert to RGB if necessary
        if img_resized.mode == 'RGBA':
            background = Image.new('RGB', img_resized.size, (255, 255, 255))
            background.paste(img_resized, mask=img_resized.split()[3])
            img_resized = background
        elif img_resized.mode != 'RGB':
            img_resized = img_resized.convert('RGB')

        img_resized.save(thumb_path, "JPEG", quality=85)
        print(f"[OK] Created thumbnail: {thumb_name}")

except ImportError:
    print("[WARNING] PIL not available, skipping thumbnail generation")

print("\n" + "=" * 60)
print("STEP 3: Add Arason dogs to Hundur adrir work")
print("=" * 60)

# Load works.json
with open(works_json, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Find and update hundur_adrir_1971
for work in data['works']:
    if work['id'] == 'hundur_adrir_1971':
        print(f"Found: {work['title']['is']}")

        # Add Arason dogs after plastic dog, before paper dogs
        # Current order: jacket, shirt, plastic, paper1, paper2
        # New order: jacket, shirt, plastic, arason1, arason2, arason3, paper1, paper2

        arason_images = []
        for dog_info in arason_dogs:
            thumb_name = dog_info["dest"].replace("-medium.jpg", "-thumb.jpg")
            arason_images.append({
                "url": f"images/hundur-adrir-1971/medium/{dog_info['dest']}",
                "caption": {
                    "en": dog_info["caption_en"],
                    "is": dog_info["caption_is"]
                },
                "thumbnail": f"images/hundur-adrir-1971/thumbs/{thumb_name}",
                "photographer": "Unknown",
                "year": "1968",
                "collection": "Pétur Arason",
                "owner": "Pétur Arason"
            })

        # Insert Arason dogs at index 3 (after plastic, before paper dogs)
        for i, arason_img in enumerate(arason_images):
            work['images'].insert(3 + i, arason_img)

        # Update materials to include cloth
        if 'cloth' not in work['materials']['en']:
            work['materials']['en'].append('cloth')
        if 'klútur' not in work['materials']['is']:
            work['materials']['is'].append('klútur')

        # Update description
        work['description'] = {
            "en": "A collection of individual dog sculptures created separately from the Hundljóð series. These dogs feature various materials including plaster, paper, plastic, cloth, and fabric elements like jacket and shirt. Dog with plastic is owned by Safnasafnið (Icelandic Folk and Outsider Art Museum), three dogs with cloth are owned by Pétur Arason, two dogs with paper are owned by Nýlistasafnið (Reykjavík Art Museum), while dog with jacket and dog with shirt are in the artist's collection. These works were exhibited at Lund Konsthall, Sweden in 2012.",
            "is": "Safn einstakra hundamynda sem gerðar voru aðskildar frá Hundljóða verkröðinni. Þessir hundar nota ýmis efni þar á meðal gifs, pappír, plast, klút og fatnaðarefni eins og jakki og skyrta. Hundur með plasti er í eigu Safnasafns, þrír hundar með klút eru í eigu Péturs Arasonar, tveir hundar með pappír eru í eigu Nýlistasafns (Listasafn Reykjavíkur), en hundur með jakka og hundur með skyrtu eru í safni listamannsins. Þessi verk voru sýnd á Lund Konsthall, Svíþjóð árið 2012."
        }

        # Update ownership
        work['ownership'] = {
            "owner": "Various collections: Safnasafnið (dog with plastic), Pétur Arason (3 dogs with cloth), Nýlistasafnið (2 dogs with paper), Artist collection (dogs with jacket and shirt)",
            "owner_is": "Ýmis söfn: Safnasafnið (hundur með plasti), Pétur Arason (3 hundar með klút), Nýlistasafnið (2 hundar með pappír), Safn listamanns (hundar með jakka og skyrtu)",
            "owner_en": "Various collections: Safnasafnið (dog with plastic), Pétur Arason (3 dogs with cloth), Nýlistasafnið (2 dogs with paper), Artist collection (dogs with jacket and shirt)"
        }

        print(f"  Added {len(arason_images)} Arason dogs")
        print(f"  Total images now: {len(work['images'])}")
        break

print("\n" + "=" * 60)
print("STEP 4: Save works.json")
print("=" * 60)

with open(works_json, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("[OK] Saved works.json")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(f"[OK] Copied {copied} Arason dog images")
print("[OK] Generated thumbnails for Arason dogs")
print("[OK] Added 3 Arason dogs to Hundur adrir work")
print("\nHundur adrir now contains 8 dogs:")
print("  1. Dog with jacket (artist collection)")
print("  2. Dog with shirt (artist collection)")
print("  3. Dog with plastic (Safnasafnid)")
print("  4. Dog with cloth #1 (Petur Arason)")
print("  5. Dog with cloth #2 (Petur Arason)")
print("  6. Dog with cloth #3 (Petur Arason)")
print("  7. Dog with paper #1 (Nylistasafnid)")
print("  8. Dog with paper #2 (Nylistasafnid)")
print("\nDone!")
