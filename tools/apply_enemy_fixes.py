#!/usr/bin/env python3
import json
import glob
import re
import os

enemies_file = "Game Project/Tales of The Dark Time/data/Enemies.json"
with open(enemies_file, "r", encoding="utf-8") as f:
    enemies = json.load(f)

# 1. Rename Dragons (54-56)
if enemies[54]["name"] != "Argentfang":
    old_name = enemies[54]["name"]
    print(f"Renaming Enemy 54: {old_name} -> Argentfang")
    enemies[54]["name"] = "Argentfang"

if enemies[55]["name"] != "Mithralis":
    old_name = enemies[55]["name"]
    print(f"Renaming Enemy 55: {old_name} -> Mithralis")
    enemies[55]["name"] = "Mithralis"

if enemies[56]["name"] != "Orichalor":
    old_name = enemies[56]["name"]
    print(f"Renaming Enemy 56: {old_name} -> Orichalor")
    enemies[56]["name"] = "Orichalor"

# 2. Balance Commander Darius (Enemy 81)
darius = enemies[81]
darius["params"] = [4500, 250, 165, 145, 120, 135, 65, 40]
darius["exp"] = 1500
darius["gold"] = 500
darius["actions"] = [
    {"conditionParam1": 0, "conditionParam2": 0, "conditionType": 0, "rating": 5, "skillId": 1},
    {"conditionParam1": 0, "conditionParam2": 0, "conditionType": 0, "rating": 6, "skillId": 19}, # Shield Breaker
    {"conditionParam1": 1, "conditionParam2": 0, "conditionType": 1, "rating": 5, "skillId": 13}, # Battle Cry Turn 1+
    {"conditionParam1": 0, "conditionParam2": 0.3, "conditionType": 2, "rating": 7, "skillId": 8}  # Heal when HP <= 30%
]
darius["dropItems"] = [
    {"dataId": 3, "denominator": 1, "kind": 2}, # Silver Greatsword (Weapon 3, 100%)
    {"dataId": 3, "denominator": 2, "kind": 3}, # Silver Plate (Armor 3, 50%)
    {"dataId": 13, "denominator": 5, "kind": 1} # Sacred Tear (Item 13, 20%)
]
darius["traits"] = [
    {"code": 22, "dataId": 0, "value": 0.95},
    {"code": 22, "dataId": 1, "value": 0.05},
    {"code": 31, "dataId": 1, "value": 0},
    {"code": 11, "dataId": 10, "value": 0.50}, # Holy resist 50%
    {"code": 11, "dataId": 11, "value": 1.50}  # Dark weakness 150%
]
darius_note = """<NUSV Bestiary Group: Guardians of Avalerion Outpost>
<NUSV Enemy Rank: Commander>
<NUSV Tier: T3>
<Action Times: 2>
<AI Priority>
HP% <= 30%: Heal, User
Turn % 3 == 0: Shield Breaker, Highest DEF
Turn 1: Battle Cry, User
Always: Attack, Lowest HP%
</AI Priority>"""
darius["note"] = darius_note

# 3. Inject AI Priority blocks to all 80 Bestiary enemies
files = glob.glob("07_Bestiary/**/*.md", recursive=True)
injected = 0
for f in files:
    if any(x in f for x in ["_audit", "README", "STANDARD", "INVENTORY", "REFERENCES"]):
        continue
    with open(f, "r", encoding="utf-8") as fp:
        content = fp.read()
    
    m_id = re.search(r"\|\s*\*\*Database ID\*\*\s*\|\s*`?(\d+)", content)
    m_ai = re.search(r"<AI Priority>[\s\S]*?</AI Priority>", content)
    if m_id and m_ai:
        eid = int(m_id.group(1))
        ai_block = m_ai.group(0)
        if eid < len(enemies) and enemies[eid]:
            e_note = enemies[eid].get("note", "")
            if "<AI Priority>" not in e_note:
                enemies[eid]["note"] = e_note + "\n" + ai_block
                injected += 1

print(f"Injected <AI Priority> into {injected} enemies in Enemies.json.")

with open(enemies_file, "w", encoding="utf-8") as f:
    json.dump(enemies, f, indent=2, ensure_ascii=False)

print("Enemies.json updated successfully!")

