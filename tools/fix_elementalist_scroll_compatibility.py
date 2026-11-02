#!/usr/bin/env python3
import json
import re
import os

PATHS = [
    "Game Project/Tales of The Dark Time/data/",
    "/mnt/DC9EA2C29EA29494/Project/Tales of The Dark Time/Tales of The Dark Time/data/"
]

ELEM_CLASSES = [
    "Elementalist - Pyromancer",
    "Elementalist - Hydromancer",
    "Elementalist - Geomancer",
    "Elementalist - Aeromancer",
    "Elementalist - Electromancer",
    "Elementalist - Cryomancer",
    "Elementalist - Ferromancer",
    "Elementalist - Echomancer"
]

ELEM_SHORT = [
    "Pyromancer", "Hydromancer", "Geomancer", "Aeromancer",
    "Electromancer", "Cryomancer", "Ferromancer", "Echomancer"
]

def fix_compat_text(text):
    if not text:
        return text

    # Helper to expand a comma-separated list of classes
    def expand_classes(match):
        tag_name = match.group(1)
        classes_raw = match.group(2)
        classes = [c.strip() for c in classes_raw.split(",")]
        
        # If any short elementalist class is in the list, ensure all full and short names are present
        has_any_elem = any(sh in classes or f"Elementalist - {sh}" in classes for sh in ELEM_SHORT)
        
        if has_any_elem:
            new_classes = []
            for c in classes:
                if c not in new_classes:
                    new_classes.append(c)
                # If short form found, ensure full form is also in list
                for full, short in zip(ELEM_CLASSES, ELEM_SHORT):
                    if c.lower() == short.lower() and full not in new_classes:
                        new_classes.append(full)
                    elif c.lower() == full.lower() and short not in new_classes:
                        new_classes.append(short)
            return f"<{tag_name}: {', '.join(new_classes)}>"
        return match.group(0)

    # Replace <Scroll Compatible: ...> and <TM Compatible: ...>
    text = re.sub(r'<(Scroll Compatible|TM Compatible):\s*([^>]+)>', expand_classes, text)
    return text

def fix_apprentice_compat(text):
    # Add elementalist classes to Apprentice spells (#85-#88) if not present
    def add_elem(match):
        tag_name = match.group(1)
        classes_raw = match.group(2)
        classes = [c.strip() for c in classes_raw.split(",")]
        for full in ELEM_CLASSES:
            if full not in classes:
                classes.append(full)
        for short in ELEM_SHORT:
            if short not in classes:
                classes.append(short)
        return f"<{tag_name}: {', '.join(classes)}>"
    
    text = re.sub(r'<(Scroll Compatible|TM Compatible):\s*([^>]+)>', add_elem, text)
    return text

def main():
    for p in PATHS:
        if not os.path.exists(p):
            continue
        print(f"Updating data in {p}...")

        skills_file = os.path.join(p, "Skills.json")
        items_file = os.path.join(p, "Items.json")

        # 1. Update Skills.json
        with open(skills_file, "r", encoding="utf-8") as f:
            skills = json.load(f)

        for s in skills:
            if not s: continue
            note = s.get("note", "")
            if any(sh in note for sh in ELEM_SHORT) or any(full in note for full in ELEM_CLASSES):
                s["note"] = fix_compat_text(note)
            elif s.get("id") in [85, 86, 87, 88]: # Apprentice spells
                s["note"] = fix_apprentice_compat(note)

        with open(skills_file, "w", encoding="utf-8") as f:
            json.dump(skills, f, indent=2, ensure_ascii=False)
        print(f"  -> Successfully updated {skills_file}")

        # 2. Update Items.json
        with open(items_file, "r", encoding="utf-8") as f:
            items = json.load(f)

        for it in items:
            if not it: continue
            note = it.get("note", "")
            eff = (it.get("effects") or [])
            skill_id = 0
            for e in eff:
                if e.get("code") == 43:
                    skill_id = e.get("dataId")
                    break

            if any(sh in note for sh in ELEM_SHORT) or any(full in note for full in ELEM_CLASSES):
                it["note"] = fix_compat_text(note)
            elif skill_id in [85, 86, 87, 88]: # Items teaching apprentice spells
                it["note"] = fix_apprentice_compat(note)

        with open(items_file, "w", encoding="utf-8") as f:
            json.dump(items, f, indent=2, ensure_ascii=False)
        print(f"  -> Successfully updated {items_file}")

if __name__ == "__main__":
    main()
