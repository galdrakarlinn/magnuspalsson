#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract complete data for thumbnail #33 from both English and Icelandic DOCX files."""

import re
import sys
from pathlib import Path
from docx import Document

# Ensure UTF-8 encoding for console output
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# File paths
EN_DOCX = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_EN_v7. 21.11.2026 .docx")
IS_DOCX = Path(r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_IS_v7_21.11.2026.docx")

def extract_thumbnail_data(doc_path, thumbnail_num):
    """Extract all data for a specific thumbnail number from a DOCX file."""
    doc = Document(doc_path)

    # Pattern to match thumbnail number (e.g., "33.", "33 ", etc.)
    pattern = rf"^\s*{thumbnail_num}[\.\s]"

    data = []
    collecting = False

    for para in doc.paragraphs:
        text = para.text.strip()

        # Check if this is our thumbnail
        if re.match(pattern, text):
            collecting = True
            data.append(text)
            continue

        # If we're collecting and hit another number, stop
        if collecting:
            # Check if this is the start of another thumbnail (any number followed by . or space)
            if re.match(r"^\s*\d+[\.\s]", text) and not text.startswith(str(thumbnail_num)):
                break
            # Collect all non-empty lines
            if text:
                data.append(text)

    return data

def parse_thumbnail_data(lines):
    """Parse the extracted lines into structured data."""
    if not lines:
        return None

    result = {
        'raw_lines': lines,
        'title': None,
        'year': None,
        'dimensions': None,
        'materials': None,
        'edition': None,
        'other_details': []
    }

    # First line usually contains the number and title
    first_line = lines[0]
    # Remove the number prefix
    title_match = re.sub(r"^\s*\d+[\.\s]+", "", first_line)
    result['title'] = title_match.strip()

    # Look for year patterns (4 digits)
    year_pattern = r'\b(19\d{2}|20\d{2})\b'

    # Look for dimensions pattern (e.g., "150 x 100 cm", "50x50x30 cm", "54,5 x 43 x 31 cm – 23 x 32 x 96 cm")
    dim_pattern = r'[\d,]+\s*[x×]\s*[\d,]+(?:\s*[x×]\s*[\d,]+)?(?:\s*(?:cm|mm|m))?(?:\s*[–-]\s*[\d,]+\s*[x×]\s*[\d,]+(?:\s*[x×]\s*[\d,]+)?)?(?:\s*(?:cm|mm|m))?'

    # Look for edition info
    edition_pattern = r'(?:edition|ed\.?|upplaga|eintök)\s*[:.]?\s*\d+(?:/\d+)?'

    for line in lines:
        # Extract year
        year_match = re.search(year_pattern, line)
        if year_match and not result['year']:
            result['year'] = year_match.group(1)

        # Extract dimensions
        dim_match = re.search(dim_pattern, line, re.IGNORECASE)
        if dim_match and not result['dimensions']:
            result['dimensions'] = dim_match.group(0)

        # Extract edition
        edition_match = re.search(edition_pattern, line, re.IGNORECASE)
        if edition_match and not result['edition']:
            result['edition'] = edition_match.group(0)

        # Check for material keywords
        material_keywords = ['wood', 'metal', 'plastic', 'canvas', 'paper', 'bronze', 'steel',
                           'acrylic', 'oil', 'watercolor', 'ink', 'mixed media',
                           'viður', 'málmur', 'plast', 'striga', 'pappír', 'brons', 'stál',
                           'olía', 'vatnslitir', 'blek', 'blandaður']

        line_lower = line.lower()
        if any(keyword in line_lower for keyword in material_keywords) and not result['materials']:
            result['materials'] = line.strip()

    # Collect other details (lines not categorized)
    for line in lines[1:]:  # Skip first line (title)
        line = line.strip()
        if line and line not in [result['year'], result['dimensions'], result['materials'], result['edition']]:
            # Only add if it's not part of already extracted data
            if result['year'] and result['year'] in line:
                continue
            if result['dimensions'] and result['dimensions'] in line:
                continue
            if result['materials'] and result['materials'] in line:
                continue
            if result['edition'] and result['edition'] in line:
                continue
            result['other_details'].append(line)

    return result

def main():
    print("=" * 80)
    print("EXTRACTING DATA FOR THUMBNAIL #33")
    print("=" * 80)

    # Extract English version
    print("\n" + "=" * 80)
    print("ENGLISH VERSION")
    print("=" * 80)
    en_lines = extract_thumbnail_data(EN_DOCX, 33)
    if en_lines:
        print("\nRaw extracted text:")
        for i, line in enumerate(en_lines, 1):
            print(f"  {i}. {line}")

        en_data = parse_thumbnail_data(en_lines)
        print("\nParsed data:")
        print(f"  Title (EN):      {en_data['title']}")
        print(f"  Year:            {en_data['year']}")
        print(f"  Dimensions:      {en_data['dimensions']}")
        print(f"  Materials (EN):  {en_data['materials']}")
        print(f"  Edition:         {en_data['edition']}")
        if en_data['other_details']:
            print(f"  Other details:")
            for detail in en_data['other_details']:
                print(f"    - {detail}")
    else:
        print("  No data found for thumbnail #33 in English DOCX")

    # Extract Icelandic version
    print("\n" + "=" * 80)
    print("ICELANDIC VERSION")
    print("=" * 80)
    is_lines = extract_thumbnail_data(IS_DOCX, 33)
    if is_lines:
        print("\nRaw extracted text:")
        for i, line in enumerate(is_lines, 1):
            print(f"  {i}. {line}")

        is_data = parse_thumbnail_data(is_lines)
        print("\nParsed data:")
        print(f"  Title (IS):      {is_data['title']}")
        print(f"  Year:            {is_data['year']}")
        print(f"  Dimensions:      {is_data['dimensions']}")
        print(f"  Materials (IS):  {is_data['materials']}")
        print(f"  Edition:         {is_data['edition']}")
        if is_data['other_details']:
            print(f"  Other details:")
            for detail in is_data['other_details']:
                print(f"    - {detail}")
    else:
        print("  No data found for thumbnail #33 in Icelandic DOCX")

    # Summary
    print("\n" + "=" * 80)
    print("BILINGUAL STRUCTURED DATA FOR THUMBNAIL #33")
    print("=" * 80)
    if en_lines and is_lines:
        print(f"""
Title:
  English:    {en_data['title'] if en_data else 'N/A'}
  Icelandic:  {is_data['title'] if is_data else 'N/A'}

Year:         {en_data['year'] if en_data and en_data['year'] else (is_data['year'] if is_data else 'N/A')}

Dimensions:   {en_data['dimensions'] if en_data and en_data['dimensions'] else (is_data['dimensions'] if is_data else 'N/A')}

Materials:
  English:    {en_data['materials'] if en_data and en_data['materials'] else 'N/A'}
  Icelandic:  {is_data['materials'] if is_data and is_data['materials'] else 'N/A'}

Edition:      {en_data['edition'] if en_data and en_data['edition'] else (is_data['edition'] if is_data else 'N/A')}
""")

        # Show all raw lines for complete reference
        print("\nCOMPLETE RAW TEXT:")
        print("\nEnglish:")
        for line in en_lines:
            print(f"  {line}")
        print("\nIcelandic:")
        for line in is_lines:
            print(f"  {line}")

if __name__ == "__main__":
    main()
