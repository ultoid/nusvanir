#!/usr/bin/env python3
import json

enemies_file = "Game Project/Tales of The Dark Time/data/Enemies.json"
troops_file = "Game Project/Tales of The Dark Time/data/Troops.json"

with open(enemies_file, "r", encoding="utf-8") as f:
    enemies = json.load(f)

with open(troops_file, "r", encoding="utf-8") as f:
    troops = json.load(f)

# Find which enemies already have at least one troop
existing_enemy_ids = set()
for t in troops:
    if not t: continue
    for m in t.get("members", []):
        existing_enemy_ids.add(m.get("enemyId"))

def default_page():
    return [{
        "conditions": {
            "actorHp": 50, "actorId": 1, "actorValid": False,
            "enemyHp": 50, "enemyIndex": 0, "enemyValid": False,
            "switchId": 1, "switchValid": False,
            "turnA": 0, "turnB": 0, "turnEnding": False, "turnValid": False
        },
        "list": [{"code": 0, "indent": 0, "parameters": []}],
        "span": 0
    }]

next_id = len(troops)
added_count = 0

for eid in range(1, len(enemies)):
    e = enemies[eid]
    if not e: continue
    ename = e.get("name", f"Enemy {eid}")
    if eid not in existing_enemy_ids:
        new_troop = {
            "id": next_id,
            "name": ename,
            "members": [
                {
                    "enemyId": eid,
                    "x": 300,
                    "y": 400,
                    "hidden": False
                }
            ],
            "pages": default_page()
        }
        troops.append(new_troop)
        next_id += 1
        added_count += 1

with open(troops_file, "w", encoding="utf-8") as f:
    json.dump(troops, f, indent=2, ensure_ascii=False)

print(f"Successfully added {added_count} troops to Troops.json! Total troops: {len(troops)-1}")

