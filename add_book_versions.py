#!/usr/bin/env python3
"""
Add open/closed book versions to Carburettor and Clutch works
"""
import json

def main():
    # Load works.json
    with open('works.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    works = data['works']

    # Find and update Carburettor (Blöndungur)
    for work in works:
        if work.get('title', {}).get('is') == 'Bílabók, Blöndungur':
            print("Found Carburettor work, adding open book image...")
            # Add the new open image at the beginning
            new_image = {
                "url": "images/bilabok-blondungur-1969/medium/automobile-carburettor-open-medium.jpg",
                "caption": {
                    "en": "Automobile, Carburettor (open)",
                    "is": "Bílabók, Blöndungur (opin)"
                },
                "thumbnail": "images/bilabok-blondungur-1969/thumbs/automobile-carburettor-open-thumb.jpg"
            }
            work['images'].insert(0, new_image)

            # Update existing image caption to indicate it's closed
            if len(work['images']) > 1:
                work['images'][1]['caption']['en'] = "Automobile, Carburettor (closed)"
                work['images'][1]['caption']['is'] = "Bílabók, Blöndungur (lokuð)"

            print(f"  Carburettor now has {len(work['images'])} image(s)")

        elif work.get('title', {}).get('is') == 'Bílabók, Kúpling':
            print("Found Clutch work, adding closed book image...")
            # Add the new closed image at the end
            new_image = {
                "url": "images/bilabok-kupling-1969/medium/automobile-clutch-closed-medium.jpg",
                "caption": {
                    "en": "Automobile, Clutch (closed)",
                    "is": "Bílabók, Kúpling (lokuð)"
                },
                "thumbnail": "images/bilabok-kupling-1969/thumbs/automobile-clutch-closed-thumb.jpg"
            }

            # Update existing image caption to indicate it's open
            if len(work['images']) > 0:
                work['images'][0]['caption']['en'] = "Automobile, Clutch (open)"
                work['images'][0]['caption']['is'] = "Bílabók, Kúpling (opin)"

            work['images'].append(new_image)
            print(f"  Clutch now has {len(work['images'])} image(s)")

    # Save updated works.json
    with open('works.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\nworks.json updated successfully!")

if __name__ == "__main__":
    main()
