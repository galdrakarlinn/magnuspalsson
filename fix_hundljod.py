import json

# Load works.json
with open('works.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Find the Hundljóð work
for work in data['works']:
    if work['title']['is'] == 'Hundljóð':
        print(f"Found work: {work['title']['is']} ({work['year']})")

        # Update the year to 1970
        work['year'] = 1970

        # Update images to include the two new ones
        work['images'] = [
            {
                "url": "images/hundaljod-1970/medium/hundaljod-01-medium.jpg",
                "caption": {
                    "en": "Dog with paper",
                    "is": "Hundur með pappír"
                },
                "photographer": "Unknown",
                "year": "1970"
            },
            {
                "url": "images/hundaljod-1970/medium/hundaljod-02-medium.jpg",
                "caption": {
                    "en": "Dog with paper",
                    "is": "Hundur með pappír"
                },
                "photographer": "Unknown",
                "year": "1970"
            }
        ]

        # Update collection information
        work['collection'] = "Nýlistasafnið (Reykjavík Art Museum)"
        work['collectionUrl'] = "https://sarpur.is/is/collection/item/588380/"

        # Update description to clarify these are dogs with paper, not the full Hundljóð series
        work['description'] = {
            "en": "Dogs with paper from the Hundljóð (Dog Poems) series. The full series includes 16 dog sculptures, usually shown in one line on a long table.",
            "is": "Hundar með pappír úr verkröðinni Hundljóð. Öll verkröðin inniheldur 16 hundamyndir sem venjulega eru sýndar í einni línu á löngum borði."
        }

        print(f"Updated work with new images and collection info")
        break

# Save back to works.json
with open('works.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Successfully updated works.json")
