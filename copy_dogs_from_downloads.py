import shutil
from pathlib import Path

# Paths
downloads_dogs = Path(r"C:\Users\veiga\Downloads\Dogs others, no straw")
project_dogs = Path(r"c:\Users\veiga\projects\magnuspalsson\images\dogs-other-1968\medium")

# Ensure destination exists
project_dogs.mkdir(parents=True, exist_ok=True)

# Map of source files to their destination names
files_to_copy = [
    ("Dog with red cloth.JPG", "dog-with-red-cloth-medium.jpg"),
    ("Dogs 6 no straw.JPG", "dogs-six-no-straw-medium.jpg"),
    ("Hundar Lund1.jpg", "dogs-lund-exhibition-01-medium.jpg"),
    ("Hundar Lund2.jpg", "dogs-lund-exhibition-02-medium.jpg"),
    ("Hundar Lund3.jpg", "dogs-lund-exhibition-03-medium.jpg"),
    ("Hundar Lund4.jpg", "dogs-lund-exhibition-04-medium.jpg"),
    ("Hundar Lund5.jpg", "dogs-lund-exhibition-05-medium.jpg"),
    ("Hundur 3 cloth owned now by P Arason.jpg", "dog-p-arason-03-medium.jpg"),
]

print("=" * 60)
print("Copying Dog Images from Downloads")
print("=" * 60)
print(f"Source: {downloads_dogs}")
print(f"Destination: {project_dogs}")
print()

copied = 0
skipped = 0
errors = 0

for source_name, dest_name in files_to_copy:
    source_path = downloads_dogs / source_name
    dest_path = project_dogs / dest_name

    if dest_path.exists():
        print(f"[SKIP] Already exists: {dest_name}")
        skipped += 1
        continue

    if not source_path.exists():
        print(f"[ERROR] Not found: {source_name}")
        errors += 1
        continue

    try:
        shutil.copy2(source_path, dest_path)
        print(f"[OK] Copied: {source_name} -> {dest_name}")
        copied += 1
    except Exception as e:
        print(f"[ERROR] Failed to copy {source_name}: {e}")
        errors += 1

print()
print("=" * 60)
print("Summary")
print("=" * 60)
print(f"Copied: {copied}")
print(f"Skipped (already exist): {skipped}")
print(f"Errors: {errors}")
print()

if copied > 0:
    print("Next step: Run thumbnail generation script for the new images")
if errors > 0:
    print("WARNING: Some files could not be copied. Check the errors above.")
