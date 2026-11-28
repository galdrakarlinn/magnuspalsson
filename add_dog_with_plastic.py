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
print("STEP 1: Find Dog with plastic work")
print("=" * 60)

# Find the hundur_dog_1971 work and extract its info
dog_plastic_image = None
dog_plastic_ownership = None

for work in data['works']:
    if work['id'] == 'hundur_dog_1971':
        print(f"Found: {work['title']['en']}")
        print(f"  Owner: {work['ownership']['owner']}")
        print(f"  Sarpur: {work['ownership']['url']}")

        dog_plastic_image = work['images'][0]
        dog_plastic_ownership = work['ownership']
        break

print("\n" + "=" * 60)
print("STEP 2: Add Dog with plastic to Hundur aðrir")
print("=" * 60)

# Find and update hundur_adrir_1971
for work in data['works']:
    if work['id'] == 'hundur_adrir_1971':
        print(f"Found: {work['title']['is']}")

        # Add dog with plastic as the third image (after jacket and shirt, before paper dogs)
        new_dog_plastic = {
            "url": dog_plastic_image['url'],
            "caption": {
                "en": "Dog with plastic (Safnasafnið collection)",
                "is": "Hundur með plasti (safn Safnasafns)"
            },
            "thumbnail": dog_plastic_image['thumbnail'],
            "photographer": "Unknown",
            "year": "1971",
            "collection": "Safnasafnið (Icelandic Folk and Outsider Art Museum)",
            "collectionUrl": dog_plastic_ownership['url'],
            "catalogNumber": dog_plastic_ownership.get('catalogNumber', '')
        }

        # Insert after shirt (index 2), before paper dogs
        work['images'].insert(2, new_dog_plastic)

        # Update materials to include plastic
        if 'plastic' not in work['materials']['en']:
            work['materials']['en'].append('plastic')
        if 'plast' not in work['materials']['is']:
            work['materials']['is'].append('plast')

        # Update description to mention dog with plastic
        work['description'] = {
            "en": "A collection of individual dog sculptures created separately from the Hundljóð series. These dogs feature various materials including plaster, paper, plastic, and fabric elements like jacket and shirt. Dog with plastic is owned by Safnasafnið (Icelandic Folk and Outsider Art Museum), two dogs with paper are owned by Nýlistasafnið (Reykjavík Art Museum), while dog with jacket and dog with shirt are in the artist's collection. These works were exhibited at Lund Konsthall, Sweden in 2012.",
            "is": "Safn einstakra hundamynda sem gerðar voru aðskildar frá Hundljóða verkröðinni. Þessir hundar nota ýmis efni þar á meðal gifs, pappír, plast og fatnaðarefni eins og jakki og skyrta. Hundur með plasti er í eigu Safnasafns, tveir hundar með pappír eru í eigu Nýlistasafns (Listasafn Reykjavíkur), en hundur með jakka og hundur með skyrtu eru í safni listamannsins. Þessi verk voru sýnd á Lund Konsthall, Svíþjóð árið 2012."
        }

        # Update ownership
        work['ownership'] = {
            "owner": "Various collections: Safnasafnið (dog with plastic), Nýlistasafnið (2 dogs with paper), Artist collection (dogs with jacket and shirt)",
            "owner_is": "Ýmis söfn: Safnasafnið (hundur með plasti), Nýlistasafnið (2 hundar með pappír), Safn listamanns (hundar með jakka og skyrtu)",
            "owner_en": "Various collections: Safnasafnið (dog with plastic), Nýlistasafnið (2 dogs with paper), Artist collection (dogs with jacket and shirt)"
        }

        print(f"  Added dog with plastic to Hundur aðrir")
        print(f"  Total images now: {len(work['images'])}")
        break

print("\n" + "=" * 60)
print("STEP 3: Remove separate hundur_dog_1971 work")
print("=" * 60)

initial_count = len(data['works'])
data['works'] = [w for w in data['works'] if w['id'] != 'hundur_dog_1971']
removed = initial_count - len(data['works'])
print(f"Removed {removed} work (hundur_dog_1971)")

print("\n" + "=" * 60)
print("STEP 4: Save works.json")
print("=" * 60)

with open(works_json, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("[OK] Saved works.json")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("[OK] Added Dog with plastic to Hundur adrir work")
print("  - Owner: Safnasafnid (Icelandic Folk and Outsider Art Museum)")
print("  - Sarpur link: https://sarpur.is/is/collection/item/1815434/")
print("  - Catalog number: S-180")
print("[OK] Removed separate hundur_dog_1971 work")
print("\nHundur adrir now contains 5 dogs:")
print("  1. Dog with jacket (artist collection)")
print("  2. Dog with shirt (artist collection)")
print("  3. Dog with plastic (Safnasafnid)")
print("  4. Dog with paper #1 (Nylistasafnid)")
print("  5. Dog with paper #2 (Nylistasafnid)")
print("\nDone!")
