#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Apply year fixes from year_fixes_template.json
"""

import json
import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_DIR = Path(__file__).parent
WORKS_JSON = PROJECT_DIR / "works.json"
FIXES_JSON = PROJECT_DIR / "year_fixes_template.json"

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def main():
    print("Apply Year Fixes")
    print("="*80)

    # Load fixes
    print("\nLoading fixes from year_fixes_template.json...")
    fixes_data = load_json(FIXES_JSON)
    fixes = fixes_data['fixes']
    print(f"  Found {len(fixes)} fix instructions")

    # Load works
    print("\nLoading works.json...")
    works_data = load_json(WORKS_JSON)
    print(f"  Found {len(works_data['works'])} works")

    # Count actions
    action_counts = {'update': 0, 'keep': 0, 'remove': 0}

    # Build work ID to index map
    work_index = {work['id']: idx for idx, work in enumerate(works_data['works'])}

    print("\n" + "="*80)
    print("APPLYING FIXES")
    print("="*80)

    for fix in fixes:
        work_id = fix['work_id']
        action = fix['action']

        if work_id not in work_index:
            print(f"WARNING: Work {work_id} not found in works.json")
            continue

        idx = work_index[work_id]
        work = works_data['works'][idx]

        if action == 'update':
            old_year = work.get('year')
            new_year = fix['docx_year']
            works_data['works'][idx]['year'] = new_year
            print(f"✓ Updated #{fix['thumbnail_number']} {work_id}: {old_year} → {new_year}")
            action_counts['update'] += 1

        elif action == 'keep':
            print(f"○ Kept #{fix['thumbnail_number']} {work_id}: {fix['current_year']} (no change)")
            action_counts['keep'] += 1

        elif action == 'remove':
            if 'thumbnail_number' in work:
                del works_data['works'][idx]['thumbnail_number']
            if 'thumbnail_title' in work:
                del works_data['works'][idx]['thumbnail_title']
            print(f"✗ Removed thumbnail from {work_id} (was #{fix['thumbnail_number']})")
            action_counts['remove'] += 1

    # Save
    print("\n" + "="*80)
    print("Saving works.json...")
    save_json(WORKS_JSON, works_data)
    print("SUCCESS!")

    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Years updated: {action_counts['update']}")
    print(f"Years kept (no change): {action_counts['keep']}")
    print(f"Thumbnails removed: {action_counts['remove']}")
    print(f"Total actions: {sum(action_counts.values())}")

if __name__ == '__main__':
    main()
