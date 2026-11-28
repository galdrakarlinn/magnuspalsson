import json
from pathlib import Path

# Paths
project_root = Path(r"c:\Users\veiga\projects\magnuspalsson")
works_json = project_root / 'works.json'

# Load works.json
print("Loading works.json...")
with open(works_json, 'r', encoding='utf-8') as f:
    data = json.load(f)

print("\n" + "=" * 60)
print("STEP 1: Fix Hundljóð work")
print("=" * 60)

for work in data['works']:
    if work['id'] == 'hundljod_1970':
        print(f"Found: {work['title']['en']}")

        # Fix title to singular "Dog Poem"
        work['title']['en'] = "Dog Poem"

        # Reorder images: overview first, then plaster-to-straw progression
        # Overview images are 24, 25, 26
        # Individual dogs progress from mostly plaster (07) to mostly straw (22)

        ordered_images = [
            # Overview images first
            {
                "url": "images/hundaljod-1970/medium/hundaljod-lr-24-medium.jpg",
                "caption": {"en": "Hundljóð series overview", "is": "Hundljóð verkröð yfirlit"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-lr-25-medium.jpg",
                "caption": {"en": "Hundljóð series overview", "is": "Hundljóð verkröð yfirlit"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-lr-26-medium.jpg",
                "caption": {"en": "Hundljóð series overview", "is": "Hundljóð verkröð yfirlit"},
                "photographer": "Unknown",
                "year": "1970"
            },
            # Individual dogs in progression order (plaster to straw)
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-07-medium.jpg",
                "caption": {"en": "Hundljóð dog 1/16 (mostly plaster)", "is": "Hundljóð hundur 1/16 (aðallega gifs)"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-08-medium.jpg",
                "caption": {"en": "Hundljóð dog 2/16", "is": "Hundljóð hundur 2/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-09-medium.jpg",
                "caption": {"en": "Hundljóð dog 3/16", "is": "Hundljóð hundur 3/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-10-medium.jpg",
                "caption": {"en": "Hundljóð dog 4/16", "is": "Hundljóð hundur 4/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-11-medium.jpg",
                "caption": {"en": "Hundljóð dog 5/16", "is": "Hundljóð hundur 5/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-12-medium.jpg",
                "caption": {"en": "Hundljóð dog 6/16", "is": "Hundljóð hundur 6/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-13-medium.jpg",
                "caption": {"en": "Hundljóð dog 7/16", "is": "Hundljóð hundur 7/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-14-medium.jpg",
                "caption": {"en": "Hundljóð dog 8/16", "is": "Hundljóð hundur 8/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-15-medium.jpg",
                "caption": {"en": "Hundljóð dog 9/16", "is": "Hundljóð hundur 9/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-16-medium.jpg",
                "caption": {"en": "Hundljóð dog 10/16", "is": "Hundljóð hundur 10/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-17-medium.jpg",
                "caption": {"en": "Hundljóð dog 11/16", "is": "Hundljóð hundur 11/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-18-medium.jpg",
                "caption": {"en": "Hundljóð dog 12/16", "is": "Hundljóð hundur 12/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-19-medium.jpg",
                "caption": {"en": "Hundljóð dog 13/16", "is": "Hundljóð hundur 13/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-20-medium.jpg",
                "caption": {"en": "Hundljóð dog 14/16", "is": "Hundljóð hundur 14/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-21-medium.jpg",
                "caption": {"en": "Hundljóð dog 15/16", "is": "Hundljóð hundur 15/16"},
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-22-medium.jpg",
                "caption": {"en": "Hundljóð dog 16/16 (mostly straw)", "is": "Hundljóð hundur 16/16 (aðallega hálm)"},
                "photographer": "Unknown",
                "year": "1970"
            }
        ]

        work['images'] = ordered_images
        print(f"  Changed title to: {work['title']['en']}")
        print(f"  Reordered images: 3 overview + 16 dogs (plaster to straw)")
        break

print("\n" + "=" * 60)
print("STEP 2: Fix Hundur aðrir ownership")
print("=" * 60)

for work in data['works']:
    if work['id'] == 'hundur_adrir_1971':
        print(f"Found: {work['title']['is']}")

        # Update ownership info for jacket and shirt dogs
        for img in work['images']:
            if 'jacket' in img['url'] or 'shirt' in img['url']:
                img['owner'] = 'Artist collection'
                img['collection'] = 'Artist collection'
                print(f"  Updated owner for: {img['caption']['en']}")

        # Update overall ownership description
        work['ownership'] = {
            "owner": "Various collections: Artist (dogs with jacket and shirt), Safnasafnið (dog with plastic), Pétur Arason (3 dogs with cloth), Nýlistasafnið (2 dogs with paper)",
            "owner_is": "Ýmis söfn: Listamaður (hundar með jakka og skyrtu), Safnasafnið (hundur með plasti), Pétur Arason (3 hundar með klút), Nýlistasafnið (2 hundar með pappír)",
            "owner_en": "Various collections: Artist (dogs with jacket and shirt), Safnasafnið (dog with plastic), Pétur Arason (3 dogs with cloth), Nýlistasafnið (2 dogs with paper)"
        }

        print(f"  Updated ownership description")
        break

print("\n" + "=" * 60)
print("STEP 3: Save works.json")
print("=" * 60)

with open(works_json, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("[OK] Saved works.json")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("[OK] Fixed Hundljod title to singular 'Dog Poem'")
print("[OK] Reordered images: 3 overview first, then 16 dogs plaster-to-straw")
print("[OK] Updated Hundur adrir ownership: jacket and shirt owned by artist")
print("\nDone!")
