from docx import Document
import re

# Read English DOCX
en_path = r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_EN_v7. 21.11.2026 .docx"
is_path = r"C:\Users\veiga\Downloads\Thumbnails Frances\thumbnail_texts_IS_v7_21.11.2026.docx"

print("=" * 80)
print("ENGLISH VERSION - Thumbnail #29")
print("=" * 80)

try:
    doc_en = Document(en_path)
    text = '\n'.join([p.text for p in doc_en.paragraphs])

    # Find thumbnail 29
    lines = text.split('\n')
    in_thumbnail_29 = False
    thumbnail_29_lines = []

    for i, line in enumerate(lines):
        if re.match(r'^29\.?\s', line.strip()) or line.strip() == '29':
            in_thumbnail_29 = True
            thumbnail_29_lines.append(line)
        elif in_thumbnail_29:
            # Stop when we hit the next number (30)
            if re.match(r'^30\.?\s', line.strip()) or line.strip() == '30':
                break
            thumbnail_29_lines.append(line)

    for line in thumbnail_29_lines:
        print(line)
except Exception as e:
    print(f"Error reading English file: {e}")

print("\n" + "=" * 80)
print("ICELANDIC VERSION - Thumbnail #29")
print("=" * 80)

try:
    doc_is = Document(is_path)
    text = '\n'.join([p.text for p in doc_is.paragraphs])

    # Find thumbnail 29
    lines = text.split('\n')
    in_thumbnail_29 = False
    thumbnail_29_lines = []

    for i, line in enumerate(lines):
        if re.match(r'^29\.?\s', line.strip()) or line.strip() == '29':
            in_thumbnail_29 = True
            thumbnail_29_lines.append(line)
        elif in_thumbnail_29:
            # Stop when we hit the next number (30)
            if re.match(r'^30\.?\s', line.strip()) or line.strip() == '30':
                break
            thumbnail_29_lines.append(line)

    for line in thumbnail_29_lines:
        print(line)
except Exception as e:
    print(f"Error reading Icelandic file: {e}")
