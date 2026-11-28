# Thumbnail Integration Plan

## Summary

We have **150 book thumbnails** to integrate with the website:
- **70 exact matches** (>80% similarity) - Ready to add images
- **60 partial matches** (50-80% similarity) - Need verification
- **20 new works** (<50% similarity) - Need to create work entries

## Files Created

1. `thumbnail_mapping_bilingual.json` - Full bilingual data for all 150 thumbnails
2. `thumbnail_mapping.csv` - Easy-to-read spreadsheet with all thumbnails
3. `thumbnail_work_matches.json` - Detailed match analysis
4. `thumbnail_match_report.csv` - Action plan for each thumbnail

## Phase 1: Exact Matches (70 works)

These thumbnails match existing works with >80% confidence. Action: Add thumbnail images to existing works.

### Examples:
- **1. Dulargerfi** → `tarnung-camoflas-tros-1962`
- **2. Erðanúborð** → `erdanubodd_1962`
- **37. Dogbook** → `dog_book_1973`
- **31. Hundljóð** → `hundljod_1970`

### Process:
1. For each exact match, copy thumbnail image to work's image folder
2. Update work entry in works.json to add new image
3. Run image processing (create medium/thumb versions if needed)
4. Update descriptions/dimensions from book data if more accurate

## Phase 2: Partial Matches (60 works)

These need manual verification - could be same work with different title, or different work entirely.

### High Priority Partial Matches to Review:

| Thumb# | Thumbnail Title | Matched Work ID | Score | Notes |
|--------|----------------|-----------------|-------|-------|
| 108 | Augntal II (Eyetalk II) | | 0.0 | Marked as NEW but Eyetalk II exists in works.json |
| 87 | Augntal (Eyetalk) | | 0.0 | Marked as NEW but Eyetalk exists |
| 79 | Lítill, Trítill, Karlsson | litill-tritill-karlsson-og-fuglarnir-1985 | 0.73 | Probably same work |
| 85 | Contours of a Baby | contours_of_a_baby_1987 | 0.77 | Probably same work |
| 29 | Fjöll (Mountains) | fjall_ceramic_pieces_1969_71 | 0.62 | Could be same ceramic work |

### Process:
1. User reviews each partial match manually
2. Decide: Is this the same work, or a different work?
3. If same: Update work title/data and add image
4. If different: Create new work entry

## Phase 3: New Works (20 works)

These appear to be works not yet in works.json. Need to create new entries.

### New Works List:

| Thumb# | Title EN | Title IS | Year | Has Image |
|--------|----------|----------|------|-----------|
| 9 | Vending I and II (Twist I and II) | Vending I og II | 1965 | ✓ |
| 15 | Egg | Egg | 1967 | ✓ |
| 16 | Króksfjarðarnes | Króksfjarðarnes | 1967 | ✓ |
| 18 | Hairy box | Loðinn kassi | 1967 | ✓ |
| 64 | Eddic Games for Everyone Part I and II | Edduleikir fyrir alla I og II | 1979 | ✓ |
| 92 | Freyskatla | Freyskatla | 1992 | ✓ |
| 103 | Ormurinn hva? | Ormurinn hva? | 1995 | ✓ |
| 112 | Smáhlutir | Smáhlutir | 1998 | ✓ |
| 117 | Þrígaldur Þursavænn | Þrígaldur Þursavænn | 2000 | ✓ |
| 118 | Nótt í London | Nótt í London | 2000 | ✓ |
| 122 | Strunz | Strunz | 2002 | ✓ |
| 131 | Stökkbreytingar | Stökkbreytingar | 2005 | ✓ |
| 134 | Ég | Ég | 2006 | ✓ |
| 135 | Jazz night at Pete and Steve's | Jazz night at Pete and Steve's | 2006 | ✓ |
| 141 | Sköpun lands | Sköpun (Mótun) lands | 2010 | ✓ |
| 142 | Jói minn | Jói minn | 2011 | ✓ |
| 146 | Einsemd | Einsemd | 2013 | ✓ |

**Note:** Some of these (like Eyetalk II, Freyskatla, Einsemd) probably DO exist in works.json but weren't matched correctly. Need to check manually.

### Process:
1. For each "new" work, search works.json manually to confirm it doesn't exist
2. If truly new: Create work entry with data from book (title, year, dimensions, materials)
3. Add thumbnail image
4. If found: Treat as partial match and update existing entry

## Phase 4: Data Quality

The book thumbnail data has more accurate information for some works:
- **Dimensions** - Often more precise than current data
- **Materials** - More detailed descriptions
- **Location/Ownership** - Current owner information
- **Series information** - Which works are part of series

### Recommended Updates:
1. Update dimensions for all matched works where book data is more precise
2. Add ownership/location data where missing
3. Add series relationships (e.g., "Kál 1-4" is series of 4 works)

## Implementation Strategy

### Option A: Manual (Safest)
1. User reviews `thumbnail_match_report.csv`
2. For each exact match, manually add thumbnail
3. For each partial match, verify then update
4. For each new work, create entry

**Pros:** Complete control, no mistakes
**Cons:** Time-consuming (150 works)

### Option B: Semi-Automated (Recommended)
1. Create Python script to handle exact matches automatically
2. User reviews partial matches (60 works)
3. User reviews new works (20 works)
4. Script updates works.json with verified changes

**Pros:** Faster, still safe for uncertain cases
**Cons:** Requires some automation code

### Option C: Fully Automated (Risky)
1. Script processes all matches automatically
2. User reviews output and fixes mistakes

**Pros:** Very fast
**Cons:** May create errors that need fixing

## Recommended Next Steps

1. **User Decision:** Which implementation strategy?
2. **Phase 1 Pilot:** Test with 5-10 exact matches first
3. **Review Results:** Make sure images and data look correct
4. **Full Phase 1:** Process all 70 exact matches
5. **Phase 2:** User reviews partial matches
6. **Phase 3:** User reviews and creates new works
7. **Phase 4:** Update dimensions/materials where needed

## Technical Notes

- Thumbnail images are in: `C:\Users\veiga\Downloads\Thumbnails Frances\Thumbnail images 10.10.26 updated 15.11.26\`
- Naming pattern: `{number} {title}.{ext}` (e.g., "37 Dogbook.jpg")
- Some thumbnails have multiple versions (29a, 29b, etc.)
- Need to process images: create medium (800px) and thumb (200px) versions
- Update works.json, works-bilingual.json, search-index.json, translations

## Questions for User

1. Which implementation strategy do you prefer?
2. Should we update dimensions/materials from book data?
3. How should we handle works with multiple thumbnail images (a, b, c variants)?
4. Should we prioritize certain works (e.g., most important pieces first)?
