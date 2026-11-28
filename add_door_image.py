#!/usr/bin/env python3
"""
Add image to Door (Hurð) work
"""
import json

def main():
    # Load works.json
    with open('works.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    works = data['works']

    # Find and update Door (Hurð)
    for work in works:
        if work.get('title', {}).get('is') == 'Bílabók, Hurð':
            print("Found Door work, adding image...")

            # Add the image
            new_image = {
                "url": "images/automobile-bok-1970-74/medium/automobile-lr-05-medium.jpg",
                "caption": {
                    "en": "Automobile, Door (open) at retrospective, Listasafn Reykjavíkur 2019",
                    "is": "Bílabók, Hurð (opin) á yfirlitssýningu, Listasafn Reykjavíkur 2019"
                },
                "thumbnail": "images/automobile-bok-1970-74/thumbs/automobile-lr-05-thumb.jpg",
                "year": "2019",
                "photographer": "Pétur Thomsen"
            }

            work['images'].append(new_image)

            # Update content status since we now have an image
            work['contentStatus'] = 'published'
            work['mediaStatus'] = 'complete'

            print(f"  Door now has {len(work['images'])} image(s)")
            print("  Updated status to: published / complete")
            break

    # Save updated works.json
    with open('works.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\nworks.json updated successfully!")

if __name__ == "__main__":
    main()
