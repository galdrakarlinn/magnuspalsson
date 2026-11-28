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
print("STEP 1: Update photographer credits for Spessi images")
print("=" * 60)

for work in data['works']:
    if work['id'] == 'hundljod_1970':
        print(f"Found: {work['title']['en']}")

        updated_count = 0
        for img in work['images']:
            # Images with "spessi" in the filename are from Spessi's book
            if 'spessi' in img['url']:
                img['photographer'] = "Spessi (Sigurgeir Sigurjónsson)"
                updated_count += 1

        print(f"  Updated {updated_count} images with Spessi photographer credit")
        print(f"  (Images 07-22, the 16 individual dogs)")
        break

print("\n" + "=" * 60)
print("STEP 2: Save works.json")
print("=" * 60)

with open(works_json, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("[OK] Saved works.json")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("[OK] Added photographer credit: Spessi (Sigurgeir Sigurjonsson)")
print("     For 16 individual dog images (07-22)")
print("     3 overview images (24-26) remain as 'Unknown'")
print("\nDone!")
