import json
import shutil
from pathlib import Path

# Paths
project_root = Path(r"c:\Users\veiga\projects\magnuspalsson")
works_json = project_root / 'works.json'

# Load works.json
print("Loading works.json...")
with open(works_json, 'r', encoding='utf-8') as f:
    data = json.load(f)

print("\n" + "=" * 60)
print("STEP 1: Remove incorrectly created works")
print("=" * 60)

# Remove the works we created incorrectly
initial_count = len(data['works'])
data['works'] = [w for w in data['works'] if w['id'] not in ['hundljod_1970', 'dogs_other_1968']]
removed = initial_count - len(data['works'])
print(f"Removed {removed} incorrectly configured works")

print("\n" + "=" * 60)
print("STEP 2: Create proper Hundljóð work")
print("=" * 60)

# Create proper Hundljóð work with correct Icelandic
hundljod_work = {
    "id": "hundljod_1970",
    "title": {
        "en": "Dog Poems",
        "is": "Hundljóð"
    },
    "year": 1970,
    "dimensions": "16 dogs, 10-50 x 31 x 21 cm each",
    "description": {
        "en": "A series of 16 dog sculptures that progress from plaster to straw, usually displayed in a single line on a long table. In the artist's words: 'There are 16 dogs, usually shown in one line on a long table. In the book both front and hind views are given of each dog. I consider this to be a kinetic poem where each part gets its full meaning only in relationship to the whole, and in fact the smallest and most miserable objects have no meaning whatsoever except in this context, which at the time presented me with a nice problem of something as opposed to nothing.'",
        "is": "Verkröð 16 hundamynda sem þróast frá gifsi til hálms, venjulega sýndar í einni línu á löngum borði. Í orðum listamannsins: 'Það eru 16 hundar, venjulega sýndir í einni línu á löngum borði. Í bókinni eru bæði fram- og afturhlið hvers hunds. Ég tel þetta vera hreyfiljóð þar sem hver hluti fær fulla merkingu sína aðeins í tengslum við heildina, og í raun hafa minnstu og erfiðustu hlutir enga merkingu nema í þessu samhengi, sem á þeim tíma gaf mér fallegt vandamál um eitthvað á móti engu.'"
    },
    "images": [
        {
            "url": "images/hundaljod-1970/medium/hundaljod-1970-spessi-07-medium.jpg",
            "caption": {"en": "Hundljóð dog 1/16", "is": "Hundljóð hundur 1/16"},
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
            "caption": {"en": "Hundljóð dog 16/16", "is": "Hundljóð hundur 16/16"},
            "photographer": "Unknown",
            "year": "1970"
        },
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
        }
    ],
    "tags": ["animals", "series", "plaster", "straw"],
    "exhibitions": [
        "manuscripts-and-sculptures-2012",
        "something-from-nothing-the-visual-realm-of-magnús-2019"
    ],
    "materials": {
        "en": ["plaster", "straw", "mixed media"],
        "is": ["gifs", "hálm", "blandaður miðill"]
    },
    "category": "sculpture"
}

print(f"Created Hundljóð work with {len(hundljod_work['images'])} images")

print("\n" + "=" * 60)
print("STEP 3: Check for existing hundar-adrir folder")
print("=" * 60)

# Check what folder exists for "other dogs"
hundar_dogs_folder = project_root / "images" / "hundar-dogs-1970"
if hundar_dogs_folder.exists():
    print(f"Found existing folder: {hundar_dogs_folder}")
    print("This folder should be used for 'Hundar aðrir' (Dogs Other)")
else:
    print("No hundar-dogs-1970 folder found")

# Note: We should NOT create dogs_other_1968 work here
# The user needs to tell us which images go in "Hundar aðrir"
# and we should use the hundar-dogs-1970 folder

print("\n" + "=" * 60)
print("STEP 4: Add Hundljóð work to data")
print("=" * 60)

data['works'].append(hundljod_work)
print("Added Hundljóð work")

print("\n" + "=" * 60)
print("STEP 5: Save works.json")
print("=" * 60)

with open(works_json, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Saved works.json with proper UTF-8 encoding")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(f"[OK] Removed incorrectly configured dog works")
print(f"[OK] Created proper Hundljóð work with correct Icelandic text")
print(f"[OK] Work points to images/hundaljod-1970/medium/ folder")
print(f"[NOTE] Did NOT create 'Hundar aðrir' work - waiting for instructions")
print(f"[NOTE] The hundar-dogs-1970 folder should be used for 'Hundar aðrir'")
print("\nDone!")
