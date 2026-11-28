import json
import shutil
import os
from pathlib import Path

# Paths
project_root = Path(r"c:\Users\veiga\projects\magnuspalsson")
dropbox_dogs = Path(r"C:\Users\veiga\Dropbox\Information for authors  27 jan 2025\Information about each work with photos - alphabetical order\Hundar (Hundljoð, Dogs) (Oli Gisla) 1970\Dogs others, no straw")

# Create folder for other dogs
other_dogs_folder = project_root / "images" / "dogs-other-1968"
other_dogs_folder.mkdir(parents=True, exist_ok=True)
(other_dogs_folder / "medium").mkdir(exist_ok=True)
(other_dogs_folder / "thumbs").mkdir(exist_ok=True)

print("=" * 60)
print("STEP 1: Copying 'Other Dogs' images from Dropbox")
print("=" * 60)

# Map of source files to their destination names and metadata
other_dogs_images = [
    {
        "source": "Dog with blue plastic NH Safnasafnið.docx",
        "skip": True,  # This is a Word doc, not an image
        "note": "Skipping Word document"
    },
    {
        "source": "Dog with old jacket sleeve Brautarholt.jpg",
        "dest": "dog-with-jacket-sleeve-medium.jpg",
        "caption_en": "Dog with old jacket sleeve",
        "caption_is": "Hundur með gömlum jakkaermum",
        "owner": "Artist collection (Brautarholt)",
        "year": "1968"
    },
    {
        "source": "Dog with red cloth.JPG",
        "dest": "dog-with-red-cloth-medium.jpg",
        "caption_en": "Dog with red cloth",
        "caption_is": "Hundur með rauðum klút",
        "owner": "Artist collection",
        "year": "1968"
    },
    {
        "source": "Dogs 6 no straw.JPG",
        "dest": "dogs-six-no-straw-medium.jpg",
        "caption_en": "Six dogs without straw",
        "caption_is": "Sex hundar án hálms",
        "owner": "Various",
        "year": "1968"
    },
    {
        "source": "Hundar Lund1.jpg",
        "dest": "dogs-lund-exhibition-01-medium.jpg",
        "caption_en": "Dogs at Lund Konsthall exhibition",
        "caption_is": "Hundar á sýningu í Lund Konsthall",
        "owner": "Exhibition view",
        "year": "2012"
    },
    {
        "source": "Hundar Lund2.jpg",
        "dest": "dogs-lund-exhibition-02-medium.jpg",
        "caption_en": "Dogs at Lund Konsthall exhibition",
        "caption_is": "Hundar á sýningu í Lund Konsthall",
        "owner": "Exhibition view",
        "year": "2012"
    },
    {
        "source": "Hundar Lund3.jpg",
        "dest": "dogs-lund-exhibition-03-medium.jpg",
        "caption_en": "Dogs at Lund Konsthall exhibition",
        "caption_is": "Hundar á sýningu í Lund Konsthall",
        "owner": "Exhibition view",
        "year": "2012"
    },
    {
        "source": "Hundar Lund4.jpg",
        "dest": "dogs-lund-exhibition-04-medium.jpg",
        "caption_en": "Dogs at Lund Konsthall exhibition",
        "caption_is": "Hundar á sýningu í Lund Konsthall",
        "owner": "Exhibition view",
        "year": "2012"
    },
    {
        "source": "Hundar Lund5.jpg",
        "dest": "dogs-lund-exhibition-05-medium.jpg",
        "caption_en": "Dogs at Lund Konsthall exhibition",
        "caption_is": "Hundar á sýningu í Lund Konsthall",
        "owner": "Exhibition view",
        "year": "2012"
    },
    {
        "source": "Hundar3_1 P Arason RS 2018.jpg",
        "dest": "dog-p-arason-01-medium.jpg",
        "caption_en": "Dog with cloth",
        "caption_is": "Hundur með klút",
        "owner": "P. Arason collection",
        "year": "1968"
    },
    {
        "source": "Hundar3_2 P Arason RS 2018.jpg",
        "dest": "dog-p-arason-02-medium.jpg",
        "caption_en": "Dog with cloth",
        "caption_is": "Hundur með klút",
        "owner": "P. Arason collection",
        "year": "1968"
    },
    {
        "source": "Hundur 3 cloth owned now by P Arason.jpg",
        "dest": "dog-p-arason-03-medium.jpg",
        "caption_en": "Dog with cloth",
        "caption_is": "Hundur með klút",
        "owner": "P. Arason collection",
        "year": "1968"
    }
]

# Copy files
for img_info in other_dogs_images:
    if img_info.get("skip"):
        print(f"[SKIP] {img_info['note']}: {img_info['source']}")
        continue

    source_path = dropbox_dogs / img_info["source"]
    dest_path = other_dogs_folder / "medium" / img_info["dest"]

    try:
        if source_path.exists():
            shutil.copy2(source_path, dest_path)
            print(f"[OK] Copied: {img_info['source']} -> {img_info['dest']}")
        else:
            print(f"[WARN] Not found (may be cloud-only): {img_info['source']}")
    except (OSError, PermissionError) as e:
        print(f"[WARN] Could not copy {img_info['source']}: {e}")
        print(f"      Will need to copy this file manually")

print("\n" + "=" * 60)
print("STEP 2: Loading works.json")
print("=" * 60)

# Load works.json
with open(project_root / 'works.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Remove the incorrectly configured Hundljóð work
print("\nRemoving old Hundljóð work...")
data['works'] = [w for w in data['works'] if w['id'] != 'hundar_dogs_1970']

print("\n" + "=" * 60)
print("STEP 3: Creating proper Hundljóð work (16 dogs series)")
print("=" * 60)

# Create proper Hundljóð work - the 16 dogs with plaster-to-straw progression
hundljod_images = []

# Add the main series images (images 7-23 appear to be the full series from Spessi book)
for i in range(7, 24):
    hundljod_images.append({
        "url": f"images/hundaljod-1970/medium/hundaljod-1970-spessi-{i:02d}-medium.jpg",
        "caption": {
            "en": f"Hundljóð dog {i-6}/16",
            "is": f"Hundljóð hundur {i-6}/16"
        },
        "photographer": "Unknown",
        "year": "1970"
    })

# Add the overview images
for i in range(24, 27):
    hundljod_images.append({
        "url": f"images/hundaljod-1970/medium/hundaljod-lr-{i}-medium.jpg",
        "caption": {
            "en": "Hundljóð series overview",
            "is": "Hundljóð verkröð yfirlit"
        },
        "photographer": "Unknown",
        "year": "1970"
    })

hundljod_work = {
    "id": "hundljod_1970",
    "title": {
        "en": "Dog Poems (Hundljod)",
        "is": "Hundljod"
    },
    "year": 1970,
    "dimensions": "16 dogs, 10-50 x 31 x 21 cm each",
    "description": {
        "en": "A series of 16 dog sculptures that progress from plaster to straw, usually displayed in a single line on a long table. In the artist's words: 'There are 16 dogs, usually shown in one line on a long table. In the book both front and hind views are given of each dog. I consider this to be a kinetic poem where each part gets its full meaning only in relationship to the whole, and in fact the smallest and most miserable objects have no meaning whatsoever except in this context, which at the time presented me with a nice problem of something as opposed to nothing.'",
        "is": "Verkrod 16 hundamynda sem throist fra gifsi til halms, venjulega syndar i einni linu a longum bordi. I ordum listamannsins: 'Thad eru 16 hundar, venjulega syndir i einni linu a longum bordi. I bokinni eru baedi fram- og afturhlid hvers hunds. Eg tel thetta vera hreyfiljod thar sem hver hluti faer fulla merkingu sina adheins i tengslum vid heildina, og i raun hafa minnstu og erfidhustu hlutir enga merkingu nema i thessu samhengi, sem a theim tima gaf mer fallegt vandamal um eithvad a moti engu.'"
    },
    "images": hundljod_images,
    "tags": ["animals", "series", "plaster", "straw"],
    "exhibitions": [
        "manuscripts-and-sculptures-2012",
        "something-from-nothing-the-visual-realm-of-magnus-2019"
    ],
    "materials": {
        "en": ["plaster", "straw", "mixed media"],
        "is": ["gifs", "halm", "blandadur midill"]
    },
    "category": "sculpture"
}

print(f"[OK] Created Hundljod work with {len(hundljod_images)} images")

print("\n" + "=" * 60)
print("STEP 4: Creating 'Dogs Other' work")
print("=" * 60)

# Create Dogs Other work
dogs_other_images = []

# Add images from the copied files (excluding exhibition views for now)
for img_info in other_dogs_images:
    if img_info.get("skip") or img_info.get("owner") == "Exhibition view":
        continue

    dogs_other_images.append({
        "url": f"images/dogs-other-1968/medium/{img_info['dest']}",
        "caption": {
            "en": img_info["caption_en"],
            "is": img_info["caption_is"]
        },
        "photographer": "Unknown",
        "year": img_info["year"],
        "owner": img_info["owner"]
    })

# Add the two dogs with paper from Nýlistasafnið
dogs_other_images.extend([
    {
        "url": "images/hundaljod-1970/medium/hundaljod-01-medium.jpg",
        "caption": {
            "en": "Dog with paper",
            "is": "Hundur með pappír"
        },
        "photographer": "Unknown",
        "year": "1970",
        "owner": "Nýlistasafnið (Reykjavík Art Museum)",
        "collectionUrl": "https://sarpur.is/is/collection/item/588380/"
    },
    {
        "url": "images/hundaljod-1970/medium/hundaljod-02-medium.jpg",
        "caption": {
            "en": "Dog with paper",
            "is": "Hundur með pappír"
        },
        "photographer": "Unknown",
        "year": "1970",
        "owner": "Nýlistasafnið (Reykjavík Art Museum)",
        "collectionUrl": "https://sarpur.is/is/collection/item/588380/"
    }
])

# Add Lund exhibition views at the end
for img_info in other_dogs_images:
    if img_info.get("owner") == "Exhibition view":
        dogs_other_images.append({
            "url": f"images/dogs-other-1968/medium/{img_info['dest']}",
            "caption": {
                "en": img_info["caption_en"],
                "is": img_info["caption_is"]
            },
            "photographer": "Unknown",
            "year": img_info["year"]
        })

dogs_other_work = {
    "id": "dogs_other_1968",
    "title": {
        "en": "Dogs (Other)",
        "is": "Hundar (Adhrir)"
    },
    "year": 1968,
    "dimensions": "Various",
    "description": {
        "en": "A collection of individual dog sculptures created separately from the Hundljod series. These dogs feature various materials including plaster, paper, cloth, plastic, and fabric elements like jacket sleeves and shirts. The works are held in various collections including Safnasafnid, Nylistasafnid, P. Arason, and the artist's collection. Many of these works were exhibited together at Lund Konsthall, Sweden in 2012.",
        "is": "Safn einstakra hundamynda sem gerdar voru adskildar fra Hundljoda verkrodinni. Thessir hundar nota ymis efni thar a medal gifs, pappir, klut, plast og fatnadarefni eins og jakkaermar og stuttermabolir. Verkin eru i ymsum sofnum thar a medal Safnasafninu, Nylistasafninu, P. Arason og safni listamannsins. Morg thessara verka voru synd saman a Lund Konsthall, Svithjod arid 2012."
    },
    "images": dogs_other_images,
    "tags": ["animals", "mixed-media"],
    "exhibitions": [
        "manuscripts-and-sculptures-2012"
    ],
    "materials": {
        "en": ["plaster", "paper", "cloth", "plastic", "fabric", "mixed media"],
        "is": ["gifs", "pappir", "klut", "plast", "efni", "blandadur midill"]
    },
    "category": "sculpture",
    "collections": {
        "en": "Various collections: Safnasafnid, Nylistasafnid (Reykjavik Art Museum), P. Arason, Artist collection",
        "is": "Ymis sofn: Safnasafnid, Nylistasafnid, P. Arason, Safn listamanns"
    }
}

print(f"[OK] Created Dogs Other work with {len(dogs_other_images)} images")

# Add both works to the data
data['works'].extend([hundljod_work, dogs_other_work])

print("\n" + "=" * 60)
print("STEP 5: Saving works.json")
print("=" * 60)

# Save back to works.json
with open(project_root / 'works.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("[OK] Successfully saved works.json")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(f"[OK] Created 'Dogs Other' folder with {len([i for i in other_dogs_images if not i.get('skip')])} images")
print(f"[OK] Created Hundljod work with {len(hundljod_images)} images")
print(f"[OK] Created Dogs Other work with {len(dogs_other_images)} images")
print(f"[OK] Both works linked to Lund Konsthall 2012 exhibition (manuscripts-and-sculptures-2012)")
print("\nDone!")
