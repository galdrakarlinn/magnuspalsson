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
print("STEP 1: Update Hundur aðrir work")
print("=" * 60)

# Find and update the hundur_adrir_1971 work
for work in data['works']:
    if work['id'] == 'hundur_adrir_1971':
        print(f"Found work: {work['title']['is']}")

        # Update year to 1968 (since these are from 1968, not 1971)
        work['year'] = 1968

        # Update description
        work['description'] = {
            "en": "A collection of individual dog sculptures created separately from the Hundljóð series. These dogs feature various materials including plaster, paper, and fabric elements like jacket and shirt. Two dogs with paper are owned by Nýlistasafnið (Reykjavík Art Museum), while dog with jacket and dog with shirt are in the artist's collection. These works were exhibited at Lund Konsthall, Sweden in 2012.",
            "is": "Safn einstakra hundamynda sem gerðar voru aðskildar frá Hundljóða verkröðinni. Þessir hundar nota ýmis efni þar á meðal gifs, pappír og fatnaðarefni eins og jakki og skyrta. Tveir hundar með pappír eru í eigu Nýlistasafns (Listaasafn Reykjavíkur), en hundur með jakka og hundur með skyrtu eru í safni listamannsins. Þessi verk voru sýnd á Lund Konsthall, Svíþjóð árið 2012."
        }

        # Update images to include all four dogs
        work['images'] = [
            {
                "url": "images/hundur-adrir-1971/medium/dogs-other-jacket-medium.jpg",
                "caption": {
                    "en": "Dog with jacket",
                    "is": "Hundur með jakka"
                },
                "thumbnail": "images/hundur-adrir-1971/thumbs/dogs-other-jacket-thumb.jpg",
                "photographer": "Unknown",
                "year": "1968"
            },
            {
                "url": "images/hundur-adrir-1971/medium/dogs-other-shirt-medium.jpg",
                "caption": {
                    "en": "Dog with shirt",
                    "is": "Hundur með skyrtu"
                },
                "thumbnail": "images/hundur-adrir-1971/thumbs/dogs-other-shirt-thumb.jpg",
                "photographer": "Unknown",
                "year": "1968"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-01-medium.jpg",
                "caption": {
                    "en": "Dog with paper (Nýlistasafnið collection)",
                    "is": "Hundur með pappír (safn Nýlistasafns)"
                },
                "thumbnail": "images/hundaljod-1970/thumbs/hundaljod-01-thumb.jpg",
                "photographer": "Unknown",
                "year": "1970",
                "collection": "Nýlistasafnið (Reykjavík Art Museum)",
                "collectionUrl": "https://sarpur.is/is/collection/item/588380/"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-02-medium.jpg",
                "caption": {
                    "en": "Dog with paper (Nýlistasafnið collection)",
                    "is": "Hundur með pappír (safn Nýlistasafns)"
                },
                "thumbnail": "images/hundaljod-1970/thumbs/hundaljod-02-thumb.jpg",
                "photographer": "Unknown",
                "year": "1970",
                "collection": "Nýlistasafnið (Reykjavík Art Museum)",
                "collectionUrl": "https://sarpur.is/is/collection/item/588380/"
            }
        ]

        # Update materials
        work['materials'] = {
            "en": ["plaster", "paper", "fabric", "mixed media"],
            "is": ["gifs", "pappír", "fatnaður", "blandaður miðill"]
        }

        # Add exhibitions
        work['exhibitions'] = ["manuscripts-and-sculptures-2012"]

        # Update ownership to reflect mixed ownership
        work['ownership'] = {
            "owner": "Various collections: Nýlistasafnið (2 dogs with paper), Artist collection (dogs with jacket and shirt)",
            "owner_is": "Ýmis söfn: Nýlistasafnið (2 hundar með pappír), Safn listamanns (hundar með jakka og skyrtu)",
            "owner_en": "Various collections: Nýlistasafnið (2 dogs with paper), Artist collection (dogs with jacket and shirt)"
        }

        print(f"Updated {work['title']['is']} with {len(work['images'])} images")
        print(f"  - Year changed to 1968")
        print(f"  - Added proper descriptions in Icelandic and English")
        print(f"  - Added 2 dogs with paper from Nýlistasafnið")
        print(f"  - Linked to Lund 2012 exhibition")
        break

print("\n" + "=" * 60)
print("STEP 2: Save works.json")
print("=" * 60)

with open(works_json, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("[OK] Saved works.json with proper UTF-8 encoding")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("[OK] Updated 'Hundur adrir' (Dogs Other) work")
print("  - 4 dogs total:")
print("    1. Dog with jacket (artist collection)")
print("    2. Dog with shirt (artist collection)")
print("    3. Dog with paper #1 (Nylistasafnid)")
print("    4. Dog with paper #2 (Nylistasafnid)")
print("  - Linked to Lund Konsthall 2012 exhibition")
print("  - Added Sarpur link for Nylistasafnid dogs")
print("\n[OK] Hundljod work remains separate with 16-dog plaster-to-straw series")
print("\nDone!")
