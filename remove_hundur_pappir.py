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
print("STEP 1: Remove hundur_pappir_1971 work")
print("=" * 60)

initial_count = len(data['works'])
data['works'] = [w for w in data['works'] if w['id'] != 'hundur_pappir_1971']
removed = initial_count - len(data['works'])

if removed > 0:
    print(f"[OK] Removed {removed} work (hundur_pappir_1971)")
    print("     This work is now part of Hundur adrir with proper images")
else:
    print("[INFO] Work not found (may have been removed already)")

print("\n" + "=" * 60)
print("STEP 2: Save works.json")
print("=" * 60)

with open(works_json, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("[OK] Saved works.json")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("[OK] Removed hundur_pappir_1971 (Dogs with paper)")
print("     The dogs with paper are now in Hundur adrir work")
print("     with proper images and Nylistasafnid attribution")
print("\nNote: Search index will update automatically on next indexing")
print("\nDone!")
