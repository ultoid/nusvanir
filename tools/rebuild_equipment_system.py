#!/usr/bin/env python3
"""
Rebuild Equipment System for Nusvanir (Tales of The Dark Time)
Overhauls Weapons.json and Armors.json with the new linear Base Equipment,
Regional & Faction Sets, and Apex Tables based on nusvanir-combat-stats/SKILL.md.
Also updates 01_Weapons.md and 02_Armors.md in the Vault and verifies database integrity.
"""

import json
import os
import shutil
from datetime import datetime

VAULT_ROOT = "/mnt/DC9EA2C29EA29494/Nusvanir_Vault"
DATA_DIR = os.path.join(VAULT_ROOT, "Game Project/Tales of The Dark Time/data")
BACKUP_DIR = os.path.join(DATA_DIR, "backups")
DOCS_DIR = os.path.join(VAULT_ROOT, "06_Sistem Game & Ekonomi/Equipment")

os.makedirs(BACKUP_DIR, exist_ok=True)
os.makedirs(DOCS_DIR, exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# Backup existing files
for fname in ["Weapons.json", "Armors.json", "Actors.json"]:
    src = os.path.join(DATA_DIR, fname)
    if os.path.exists(src):
        dst = os.path.join(BACKUP_DIR, f"{fname}.bak_{timestamp}")
        shutil.copy2(src, dst)
        print(f"Backed up {fname} to {dst}")

# -------------------------------------------------------------
# WEAPON DEFINITIONS
# -------------------------------------------------------------
weapons_data = [None] # 1-indexed

wtype_names = {
    1: "Long Sword (2H)",
    2: "Sword",
    3: "Gloves",
    4: "Spear",
    5: "Axe",
    6: "Staff",
    7: "Rune",
    8: "Long Bow (2H)",
    9: "Crossbow",
    10: "Dagger"
}

def add_weapon(name, wtypeId, tier_str, atk, mat, params_override, note, desc, price, iconIndex, is_2h=False, elemId=1, extra_info=""):
    wid = len(weapons_data)
    params = [0, 0, atk, 0, mat, 0, 0, 0]
    if params_override:
        params = params_override
    
    traits = []
    # Attack Element
    traits.append({"code": 31, "dataId": elemId, "value": 0})
    
    # 2H seals Secondary Weapon (slot 2 -> dataId 2)
    if is_2h:
        traits.append({"code": 54, "dataId": 2, "value": 0})
        if "<NUSV Hand Slot: 2H Primary+Secondary>" not in note:
            note = "<NUSV Hand Slot: 2H Primary+Secondary>\n" + note
    else:
        if "<NUSV Hand Slot: 1H Primary>" not in note:
            note = "<NUSV Hand Slot: 1H Primary>\n" + note
            
    item = {
        "id": wid,
        "animationId": 0,
        "description": desc,
        "etypeId": 1,
        "traits": traits,
        "iconIndex": iconIndex,
        "name": name,
        "note": note.strip(),
        "params": params,
        "price": price,
        "wtypeId": wtypeId,
        # Metadata for documentation generator
        "_meta": {
            "tier": tier_str,
            "atk": atk,
            "mat": mat,
            "is_2h": is_2h,
            "elemId": elemId,
            "extra_info": extra_info
        }
    }
    weapons_data.append(item)
    return wid

print("Building Weapons database...")

# 1. Base Long Swords (wtypeId: 1, 2H)
add_weapon("Iron Greatsword", 1, "T1", 30, 0, [0,0,30,0,0,0,-2,0], "<STR: +2>\n<Action Speed: -2>\n<NUSV Rarity: Common>", "Pedang besar dua tangan tempaan besi standar petualang.", 2500, 102, is_2h=True, extra_info="2H; Action Speed -2")
add_weapon("Steel Greatsword", 1, "T2", 48, 0, [0,0,48,0,0,0,-3,0], "<STR: +4>\n<Max SP: +10>\n<Action Speed: -3>\n<NUSV Rarity: Uncommon>", "Pedang tebas baja kokoh dengan bilah lebih berat dan padat.", 10000, 103, is_2h=True, extra_info="2H; Action Speed -3")
add_weapon("Silver Greatsword", 1, "T3", 72, 0, [0,0,72,0,0,0,-4,0], "<STR: +7>\n<Max SP: +15>\n<Action Speed: -4>\n<NUSV Rarity: Rare>", "Pedang perak murni yang sangat tajam dan ditakuti makhluk halus.", 35000, 104, is_2h=True, extra_info="2H; Action Speed -4; Anti-Undead")
add_weapon("Mithril Greatsword", 1, "T4", 105, 0, [0,0,105,0,0,0,-3,0], "<STR: +11>\n<Max SP: +25>\n<Critical Damage: +10%>\n<Action Speed: -3>\n<NUSV Rarity: Epic>", "Bilah mithril ringan yang melipatgandakan daya tebas fisik.", 120000, 105, is_2h=True, extra_info="2H; Action Speed -3; Ringan")
add_weapon("Adamantite Greatsword", 1, "T5", 150, 0, [0,0,150,0,0,0,-5,0], "<STR: +16>\n<Max SP: +40>\n<Critical Damage: +15%>\n<Action Speed: -5>\n<Armor Penetration: +10%>\n<NUSV Rarity: Legendary>", "Pedang terberat dari bijih adamantite penembus zirah baja.", 500000, 106, is_2h=True, extra_info="2H; Action Speed -5; Armor Piercing +10%")

# 2. Base Swords (wtypeId: 2, 1H)
add_weapon("Iron Sword", 2, "T1", 22, 0, None, "<STR: +1>\n<VIT: +1>\n<NUSV Rarity: Common>", "Pedang satu tangan seimbang standar prajurit gilda.", 2200, 96, extra_info="1H Primary")
add_weapon("Steel Sword", 2, "T2", 36, 0, None, "<STR: +3>\n<VIT: +2>\n<NUSV Rarity: Uncommon>", "Pedang baja tempaan halus dengan bilah tajam dan kokoh.", 9000, 97, extra_info="1H Primary")
add_weapon("Silver Sword", 2, "T3", 56, 0, [0,0,56,0,0,0,0,2], "<STR: +5>\n<VIT: +3>\n<LUK: +2>\n<NUSV Rarity: Rare>", "Pedang bersepuh perak murni penangkal kutukan dan siluman.", 30000, 98, extra_info="1H Primary; Anti-Demonic")
add_weapon("Mithril Sword", 2, "T4", 82, 0, None, "<STR: +8>\n<VIT: +4>\n<Critical Damage: +8%>\n<NUSV Rarity: Epic>", "Pedang mithril bercahaya redup dengan ayunan sangat gesit.", 100000, 99, extra_info="1H Primary")
add_weapon("Adamantite Sword", 2, "T5", 118, 0, None, "<STR: +12>\n<VIT: +6>\n<Critical Damage: +12%>\n<NUSV Rarity: Legendary>", "Bilah logam adamantite legendaris yang tak dapat tergores.", 450000, 100, extra_info="1H Primary")

# 3. Base Gloves (wtypeId: 3, 1H)
add_weapon("Leather Knuckles", 3, "T1", 18, 0, None, "<STR: +1>\n<AGI: +1>\n<NUSV Rarity: Common>", "Sarung tinju kulit berlapis besi sederhana praktisi bela diri.", 2000, 108, extra_info="1H Primary; SP Regen +1%")
add_weapon("Steel Knuckles", 3, "T2", 30, 0, None, "<STR: +2>\n<AGI: +3>\n<NUSV Rarity: Uncommon>", "Tinju baja bergigi tumpul untuk memperkeras hantaman tinju.", 8500, 109, extra_info="1H Primary; SP Regen +2%")
add_weapon("Silver Claws", 3, "T3", 48, 0, [0,0,48,0,0,0,0,2], "<STR: +4>\n<AGI: +5>\n<LUK: +2>\n<Critical Rate: +5%>\n<NUSV Rarity: Rare>", "Cakar tempur perak runcing yang menyasar celah vital lawan.", 28000, 110, extra_info="1H Primary; Critical Rate +5%")
add_weapon("Mithril Claws", 3, "T4", 72, 0, [0,0,72,0,0,0,3,0], "<STR: +7>\n<AGI: +8>\n<Critical Damage: +10%>\n<Action Speed: +3>\n<NUSV Rarity: Epic>", "Cakar mithril aerodinamis untuk pukulan berkecepatan tinggi.", 95000, 111, extra_info="1H Primary; Action Speed +3")
add_weapon("Adamantite Cestus", 3, "T5", 106, 0, [0,0,106,0,0,0,5,0], "<STR: +10>\n<AGI: +12>\n<Critical Damage: +15%>\n<Action Speed: +5>\n<NUSV Rarity: Legendary>", "Pelindung tinju adamantite berdaya bentur penghancur batu.", 420000, 112, extra_info="1H Primary; Action Speed +5")

# 4. Base Spears (wtypeId: 4, 1H)
add_weapon("Iron Spear", 4, "T1", 20, 0, None, "<STR: +1>\n<DEX: +1>\n<Armor Penetration: +5%>\n<NUSV Rarity: Common>", "Tombak besi bertangkai kayu dengan daya tusuk stabil.", 2100, 114, extra_info="1H Primary; Armor Piercing +5%")
add_weapon("Steel Lance", 4, "T2", 34, 0, None, "<STR: +3>\n<DEX: +2>\n<Armor Penetration: +8%>\n<NUSV Rarity: Uncommon>", "Tombak baja lancip standar barisan penusuk infanteri.", 8800, 115, extra_info="1H Primary; Armor Piercing +8%")
add_weapon("Silver Halberd", 4, "T3", 54, 0, None, "<STR: +5>\n<DEX: +4>\n<Armor Penetration: +12%>\n<NUSV Rarity: Rare>", "Tombak berbilah kapak perak untuk menusuk sekaligus menebas.", 29000, 116, extra_info="1H Primary; Armor Piercing +12%")
add_weapon("Mithril Spear", 4, "T4", 78, 0, None, "<STR: +8>\n<DEX: +6>\n<Critical Damage: +8%>\n<Armor Penetration: +15%>\n<NUSV Rarity: Epic>", "Tombak ringan berujung mithril yang mampu menembus pelat tebal.", 98000, 117, extra_info="1H Primary; Armor Piercing +15%")
add_weapon("Adamantite Lance", 4, "T5", 112, 0, None, "<STR: +12>\n<DEX: +9>\n<Critical Damage: +12%>\n<Armor Penetration: +20%>\n<NUSV Rarity: Legendary>", "Tombak kavaleri terkeras pemecah formasi pertahanan musuh.", 440000, 118, extra_info="1H Primary; Armor Piercing +20%")

# 5. Base Axes (wtypeId: 5, 1H)
add_weapon("Iron Axe", 5, "T1", 26, 0, None, "<STR: +2>\n<Critical Damage: +5%>\n<NUSV Rarity: Common>", "Kapak besi bergagang kayu dengan momentum ayunan berat.", 2400, 120, extra_info="1H Primary; Critical Damage +5%")
add_weapon("Steel War Axe", 5, "T2", 42, 0, None, "<STR: +5>\n<Critical Damage: +10%>\n<NUSV Rarity: Uncommon>", "Kapak perang baja dengan mata pisau tebal pemecah tameng.", 9500, 121, extra_info="1H Primary; Critical Damage +10%")
add_weapon("Silver Cleaver", 5, "T3", 64, 0, [0,0,64,0,0,0,0,2], "<STR: +8>\n<LUK: +2>\n<Critical Damage: +15%>\n<NUSV Rarity: Rare>", "Kapak perak tajam dengan potensi hantaman kritikal tinggi.", 32000, 122, extra_info="1H Primary; Critical Damage +15%")
add_weapon("Mithril Battleaxe", 5, "T4", 92, 0, None, "<STR: +12>\n<Critical Damage: +20%>\n<NUSV Rarity: Epic>", "Kapak perang mithril berbobot pas untuk ayunan mematikan.", 110000, 123, extra_info="1H Primary; Stun Chance 15%")
add_weapon("Adamantite Executioner", 5, "T5", 132, 0, None, "<STR: +18>\n<Critical Damage: +30%>\n<NUSV Rarity: Legendary>", "Kapak algojo raksasa pemenggal zirah paling tebal di Nusvanir.", 480000, 124, extra_info="1H Primary; Stun Chance 25%")

# 6. Base Staves (wtypeId: 6, 1H)
add_weapon("Pine Staff", 6, "T1", 0, 18, [0,10,0,0,18,0,0,0], "<INT: +2>\n<Max MP: +10>\n<MRG Plus: +0.5%>\n<NUSV Rarity: Common>", "Tongkat sihir kayu pinus sederhana pemandu aliran Mana.", 2000, 126, extra_info="1H Primary; MP Regen +0.5%")
add_weapon("Oak Staff", 6, "T2", 0, 32, [0,20,0,0,32,0,0,0], "<INT: +4>\n<Max MP: +20>\n<MRG Plus: +1.0%>\n<NUSV Rarity: Uncommon>", "Tongkat kayu ek padat yang memperkuat fokus mantra dasar.", 8500, 127, extra_info="1H Primary; MP Regen +1.0%")
add_weapon("Hardwood Staff", 6, "T3", 0, 50, [0,35,0,0,50,4,0,0], "<INT: +7>\n<Max MP: +35>\n<MDF: +4>\n<MRG Plus: +1.5%>\n<NUSV Rarity: Rare>", "Tongkat jati purba berenergi alam yang menstabilkan Mana.", 28000, 128, extra_info="1H Primary; MP Regen +1.5%")
add_weapon("Spiritwood Staff", 6, "T4", 0, 74, [0,55,0,0,74,8,0,0], "<INT: +11>\n<Max MP: +55>\n<MDF: +8>\n<NUSV Rarity: Epic>", "Tongkat kayu arwah Aksuara yang menghemat konsumsi energi sihir.", 95000, 129, extra_info="1H Primary; MP Cost -10%")
add_weapon("Elderwood Staff", 6, "T5", 0, 108, [0,80,0,0,108,12,0,0], "<INT: +16>\n<Max MP: +80>\n<MDF: +12>\n<NUSV Rarity: Legendary>", "Tongkat kayu purba Maharuha penyalur sihir tingkat tinggi.", 420000, 130, extra_info="1H Primary; MP Cost -15%")

# 7. Base Runes (wtypeId: 7, 1H)
add_weapon("Mana Rune", 7, "T1", 0, 18, [0,15,0,0,18,0,0,0], "<INT: +2>\n<Max MP: +15>\n<MRG Plus: +0.5%>\n<NUSV Rarity: Common>", "Batu rune kristal bening penyerap energi Mana murni.", 2000, 187, elemId=1, extra_info="Neutral/Arcane; MP Regen +0.5%")
add_weapon("Fire Rune", 7, "T2", 0, 34, [0,0,0,0,34,0,0,0], "<INT: +4>\n<STR: +2>\n<NUSV Rarity: Uncommon>", "Batu rune merah menyala penyalur kobaran sihir api.", 8500, 188, elemId=2, extra_info="Fire Element; Burn Rate +20%")
add_weapon("Water Rune", 7, "T2", 0, 34, [0,0,0,0,34,0,0,0], "<INT: +4>\n<VIT: +2>\n<NUSV Rarity: Uncommon>", "Batu rune biru jernih pengalir sihir air dan pemulihan.", 8500, 189, elemId=3, extra_info="Water Element; Healing +15%")
add_weapon("Earth Rune", 7, "T2", 0, 34, [0,0,0,6,34,0,0,0], "<INT: +4>\n<DEF: +6>\n<NUSV Rarity: Uncommon>", "Batu rune cokelat padat pemanggil keteguhan daya bumi.", 8500, 190, elemId=4, extra_info="Earth Element; Stun Rate +15%")
add_weapon("Wind Rune", 7, "T2", 0, 34, [0,0,0,0,34,0,2,0], "<INT: +4>\n<AGI: +3>\n<NUSV Rarity: Uncommon>", "Batu rune hijau zamrud pemanggil pusaran angin cepat.", 8500, 191, elemId=5, extra_info="Wind Element; Action Speed +2")
add_weapon("Thunder Rune", 7, "T3", 0, 54, [0,0,0,0,54,0,0,0], "<INT: +7>\n<DEX: +3>\n<NUSV Rarity: Rare>", "Batu rune kuning percikan petir pelumpuh saraf musuh.", 28000, 187, elemId=6, extra_info="Electric Element; Paralyze +20%")
add_weapon("Ice Rune", 7, "T3", 0, 54, [0,0,0,0,54,0,0,3], "<INT: +7>\n<LUK: +3>\n<NUSV Rarity: Rare>", "Batu rune es glasial pembeku gerakan dan aliran darah.", 28000, 188, elemId=7, extra_info="Ice Element; Freeze/Slow +20%")
add_weapon("Steel Rune", 7, "T3", 0, 54, [0,0,0,0,54,0,0,0], "<INT: +7>\n<VIT: +4>\n<Armor Penetration: +15%>\n<NUSV Rarity: Rare>", "Batu rune logam keras penghantar getaran penembus zirah.", 28000, 189, elemId=8, extra_info="Steel Element; Armor Piercing +15%")
add_weapon("Echo Rune", 7, "T3", 0, 54, [0,0,0,0,54,0,0,4], "<INT: +7>\n<LUK: +4>\n<NUSV Rarity: Rare>", "Batu rune resonansi suara pembungkam mantra penyihir.", 28000, 190, elemId=9, extra_info="Sound Element; Silence Rate +25%")
add_weapon("Light Rune", 7, "T4", 0, 82, [0,0,0,0,82,0,0,5], "<INT: +11>\n<LUK: +5>\n<Element Amplify Holy: +30%>\n<NUSV Rarity: Epic>", "Batu rune cahaya suci pemusnah iblis dan kutukan gelap.", 95000, 191, elemId=10, extra_info="Holy Element; Anti-Undead +30%")
add_weapon("Dark Rune", 7, "T4", 0, 82, [0,0,0,0,82,0,0,5], "<INT: +11>\n<LUK: +5>\n<Element Amplify Dark: +30%>\n<NUSV Rarity: Epic>", "Batu rune obsidian gelap penabur kutukan pengerat sukma.", 95000, 187, elemId=11, extra_info="Dark Element; Curse/Poison +30%")
add_weapon("Void Rune", 7, "T5", 0, 122, [0,0,0,0,122,0,0,8], "<INT: +16>\n<LUK: +8>\n<True Damage Boost: +20%>\n<NUSV Rarity: Legendary>", "Batu rune kehampaan kosmik penghancur batas pertahanan.", 450000, 188, elemId=1, extra_info="Void Element; True Damage / Def Ignore")

# 8. Base Long Bows (wtypeId: 8, 2H)
add_weapon("Pine Longbow", 8, "T1", 22, 0, None, "<DEX: +2>\n<Ranged>\n<Hit Rate: +3%>\n<NUSV Rarity: Common>", "Busur panjang kayu pinus lentur standar pemburu pemula.", 2100, 192, is_2h=True, extra_info="2H; <Ranged>; Hit Rate +3%")
add_weapon("Oak Longbow", 8, "T2", 36, 0, [0,0,36,0,0,0,0,1], "<DEX: +4>\n<LUK: +1>\n<Ranged>\n<Hit Rate: +5%>\n<NUSV Rarity: Uncommon>", "Busur kayu ek dengan tarikan tali kencang dan akurat.", 8800, 193, is_2h=True, extra_info="2H; <Ranged>; Hit Rate +5%")
add_weapon("Hardwood Longbow", 8, "T3", 56, 0, [0,0,56,0,0,0,0,2], "<DEX: +7>\n<LUK: +2>\n<Ranged>\n<Critical Rate: +5%>\n<NUSV Rarity: Rare>", "Busur jati berdaya pegas tinggi pembidik titik mematikan.", 29000, 194, is_2h=True, extra_info="2H; <Ranged>; Critical Rate +5%")
add_weapon("Spiritwood Bow", 8, "T4", 82, 0, None, "<DEX: +11>\n<Critical Damage: +10%>\n<Ranged>\n<Critical Rate: +8%>\n<NUSV Rarity: Epic>", "Busur kayu arwah yang melesatkan anak panah berkecepatan angin.", 98000, 195, is_2h=True, extra_info="2H; <Ranged>; Critical Rate +8%")
add_weapon("Elderwood Greatbow", 8, "T5", 118, 0, None, "<DEX: +16>\n<Critical Damage: +15%>\n<Ranged>\n<Critical Rate: +12%>\n<NUSV Rarity: Legendary>", "Busur agung purba penembus benteng dari jarak sangat jauh.", 440000, 196, is_2h=True, extra_info="2H; <Ranged>; Critical Rate +12%")

# 9. Base Crossbows (wtypeId: 9, 1H)
add_weapon("Iron Crossbow", 9, "T1", 24, 0, None, "<DEX: +1>\n<STR: +1>\n<Ranged>\n<Armor Penetration: +5%>\n<NUSV Rarity: Common>", "Busur silang mekanis besi berpicu pegas sederhana.", 2300, 198, extra_info="1H Primary; <Ranged>; Armor Piercing +5%")
add_weapon("Steel Repeater", 9, "T2", 40, 0, None, "<DEX: +3>\n<STR: +2>\n<Ranged>\n<Armor Penetration: +8%>\n<NUSV Rarity: Uncommon>", "Busur silang baja berkecepatan kokang dan tembak stabil.", 9200, 199, extra_info="1H Primary; <Ranged>; Armor Piercing +8%")
add_weapon("Silver Arbalest", 9, "T3", 60, 0, None, "<DEX: +5>\n<STR: +3>\n<Ranged>\n<Armor Penetration: +12%>\n<NUSV Rarity: Rare>", "Arbalest perak bertekanan tinggi penembus tameng tebal.", 31000, 200, extra_info="1H Primary; <Ranged>; Armor Piercing +12%")
add_weapon("Mithril Repeater", 9, "T4", 88, 0, None, "<DEX: +8>\n<STR: +5>\n<Ranged>\n<Armor Penetration: +16%>\n<NUSV Rarity: Epic>", "Busur mekanis mithril berbobot ringan untuk berondongan baut.", 105000, 201, extra_info="1H Primary; <Ranged>; Armor Piercing +16%")
add_weapon("Adamantite Arbalest", 9, "T5", 126, 0, None, "<DEX: +12>\n<STR: +7>\n<Ranged>\n<Armor Penetration: +20%>\n<NUSV Rarity: Legendary>", "Mesin pelontar baut adamantite pemecah zirah baja berat.", 460000, 202, extra_info="1H Primary; <Ranged>; Armor Piercing +20%")

# 10. Base Daggers (wtypeId: 10, 1H)
add_weapon("Iron Dagger", 10, "T1", 16, 0, [0,0,16,0,0,0,2,0], "<DEX: +1>\n<AGI: +1>\n<Finesse>\n<Action Speed: +2>\n<NUSV Rarity: Common>", "Belati besi kecil yang sangat lincah untuk tikaman kilat.", 1800, 204, extra_info="1H Primary; <Finesse>; Action Speed +2")
add_weapon("Steel Dagger", 10, "T2", 28, 0, None, "<DEX: +3>\n<AGI: +2>\n<Finesse>\n<Critical Rate: +4%>\n<NUSV Rarity: Uncommon>", "Belati baja bermata ganda yang disukai para pencuri dan pengintai.", 8000, 205, extra_info="1H Primary; <Finesse>; Critical Rate +4%")
add_weapon("Silver Stiletto", 10, "T3", 44, 0, [0,0,44,0,0,0,0,2], "<DEX: +5>\n<AGI: +4>\n<LUK: +2>\n<Finesse>\n<Critical Rate: +7%>\n<NUSV Rarity: Rare>", "Belati stiletto ramping penembus celah sambungan baju zirah.", 27000, 206, extra_info="1H Primary; <Finesse>; Critical Rate +7%")
add_weapon("Mithril Dirk", 10, "T4", 66, 0, [0,0,66,0,0,0,4,0], "<DEX: +8>\n<AGI: +6>\n<Critical Damage: +10%>\n<Finesse>\n<Action Speed: +4>\n<NUSV Rarity: Epic>", "Belati mithril tanpa bobot pemasti serangan kritikal dari balik bayang.", 92000, 207, extra_info="1H Primary; <Finesse>; Action Speed +4")
add_weapon("Adamantite Kris", 10, "T5", 96, 0, None, "<DEX: +12>\n<AGI: +9>\n<Critical Damage: +15%>\n<Finesse>\n<Critical Rate: +12%>\n<NUSV Rarity: Legendary>", "Keris berlekuk adamantite legendaris penyobek daging lawan.", 410000, 208, extra_info="1H Primary; <Finesse>; Critical Rate +12%")

# -------------------------------------------------------------
# FACTION WEAPONS
# -------------------------------------------------------------
# Mandalagiri (T1)
add_weapon("Mandalagiri Broadsword", 2, "T1", 24, 0, None, "<STR: +2>\n<NUSV Set: Mandalagiri>\n<NUSV Rarity: Common>", "Pedang tebas lebar senjata resmi pasukan infanteri Mandalagiri.", 2600, 96, extra_info="1H; Set Mandalagiri (1/5)")
add_weapon("Mandalagiri Halberd", 4, "T1", 22, 0, None, "<STR: +1>\n<DEX: +1>\n<Armor Penetration: +5%>\n<NUSV Set: Mandalagiri>\n<NUSV Rarity: Common>", "Tombak berkapak penjaga jarak lawan dalam barisan tombak.", 2600, 114, extra_info="1H; Set Mandalagiri (1/5); Piercing +5%")

# Loka Cakra (T2)
add_weapon("Loka Cakra Focus Staff", 6, "T2", 0, 35, [0,25,0,0,35,0,0,0], "<INT: +5>\n<Max MP: +25>\n<NUSV Set: Loka Cakra>\n<NUSV Rarity: Uncommon>", "Tongkat media ciptaan Cassian pengonversi hayat menjadi Mana.", 9000, 127, extra_info="1H; Set Loka Cakra (1/4)")
add_weapon("Loka Cakra Arcane Rune", 7, "T2", 0, 36, [0,0,0,0,36,0,0,2], "<INT: +5>\n<LUK: +2>\n<NUSV Set: Loka Cakra>\n<NUSV Rarity: Uncommon>", "Batu rune buatan dengan sirkuit energi manipulasi medan gaya.", 9000, 187, elemId=1, extra_info="1H; Set Loka Cakra (1/4)")

# Cakrawala Bandit (T2)
add_weapon("Outcast Curved Scimitar", 2, "T2", 38, 0, None, "<DEX: +3>\n<AGI: +2>\n<Finesse>\n<NUSV Set: Cakrawala Outcast>\n<NUSV Rarity: Uncommon>", "Pedang lengkung pembegal gurun pembuka luka pendarahan.", 9200, 97, extra_info="1H; <Finesse>; Set Cakrawala (1/4)")
add_weapon("Desert Viper Dagger", 10, "T2", 30, 0, None, "<DEX: +4>\n<AGI: +3>\n<Finesse>\n<NUSV Set: Cakrawala Outcast>\n<NUSV Rarity: Uncommon>", "Belati bertakik racun bisa ular gurun pembunuh senyap.", 8800, 205, extra_info="1H; <Finesse>; Set Cakrawala (1/4)")
add_weapon("Outcast Hand Crossbow", 9, "T2", 40, 0, [0,0,40,0,0,0,2,0], "<DEX: +4>\n<STR: +2>\n<Ranged>\n<Action Speed: +2>\n<NUSV Set: Cakrawala Outcast>\n<NUSV Rarity: Uncommon>", "Busur silang satu tangan favorit perampok oasis dari kejauhan.", 9400, 199, extra_info="1H; <Ranged>; Set Cakrawala (1/4)")

# Sylvana (T3)
add_weapon("Sylvana Aksuara Bow", 8, "T3", 58, 0, [0,0,58,0,0,0,0,3], "<DEX: +8>\n<LUK: +3>\n<Ranged>\n<Critical Rate: +8%>\n<NUSV Set: Sylvana>\n<NUSV Rarity: Rare>", "Busur hidup yang ditumbuhkan langsung dari akar suci Aksuara.", 32000, 194, is_2h=True, extra_info="2H; <Ranged>; Set Sylvana (1/4)")
add_weapon("Sylvana Silver Rapier", 2, "T3", 54, 0, [0,0,54,0,0,0,2,0], "<DEX: +6>\n<AGI: +4>\n<Finesse>\n<Action Speed: +2>\n<NUSV Set: Sylvana>\n<NUSV Rarity: Rare>", "Pedang tusuk perak ramping penari pedang penjaga Maharuna.", 30000, 98, extra_info="1H; <Finesse>; Set Sylvana (1/4)")
add_weapon("Sylvana Fan Dagger", 10, "T3", 46, 0, None, "<DEX: +5>\n<AGI: +6>\n<Finesse>\n<NUSV Set: Sylvana>\n<NUSV Rarity: Rare>", "Kipas belati berbilah tajam penepis tebasan dari arah tak terduga.", 28000, 206, extra_info="1H; <Finesse>; Set Sylvana (1/4)")

# Brahma-Kera Hanorok (T3)
add_weapon("Brahma-Kera Cliffstaff", 6, "T3", 50, 20, [0,0,50,0,20,0,0,0], "<STR: +6>\n<AGI: +4>\n<NUSV Set: Brahma-Kera>\n<NUSV Rarity: Rare>", "Tongkat kayu ulin Kiskendha Giri berdaya pukul pematah tulang.", 31000, 128, extra_info="1H; Set Brahma-Kera (1/4)")
add_weapon("Brahma-Kera Stone Fists", 3, "T3", 52, 0, None, "<STR: +6>\n<DEX: +4>\n<NUSV Set: Brahma-Kera>\n<NUSV Rarity: Rare>", "Cakar batu ukir prasasti purba senjata bela diri mematikan kera wira.", 30000, 110, extra_info="1H; Set Brahma-Kera (1/4)")

# Agnigarba Troliogoro (T3)
add_weapon("Agnigarba Magma Cleaver", 5, "T3", 66, 0, None, "<STR: +9>\n<Max SP: +15>\n<Critical Damage: +15%>\n<NUSV Set: Agnigarba>\n<NUSV Rarity: Rare>", "Kapak tebas bersuhu membara pembelah batu dan tengkorak.", 33000, 122, elemId=2, extra_info="1H; Fire Element; Set Agnigarba (1/5)")
add_weapon("Grok Ironbone Greatblade", 1, "T3", 76, 0, [0,0,76,0,0,0,-4,0], "<STR: +11>\n<VIT: +4>\n<Action Speed: -4>\n<NUSV Set: Agnigarba>\n<NUSV Rarity: Rare>", "Pedang raksasa campuran tulang monster dan besi hitam sang kepala suku.", 36000, 104, is_2h=True, extra_info="2H; Set Agnigarba (1/5)")
add_weapon("Agnigarba Horn Spear", 4, "T3", 56, 0, None, "<STR: +7>\n<DEX: +4>\n<Armor Penetration: +15%>\n<NUSV Set: Agnigarba>\n<NUSV Rarity: Rare>", "Tombak pemburu puncak gunung berujung tanduk Arkananta purba.", 31000, 116, extra_info="1H; Set Agnigarba (1/5)")

# Biksu Cahaya (T4)
add_weapon("Biksu Cahaya Prayer Beads", 3, "T4", 70, 55, [0,0,70,0,55,0,0,0], "<STR: +7>\n<INT: +7>\n<NUSV Set: Biksu Cahaya>\n<NUSV Rarity: Epic>", "Tasbih kayu cendana berselubung sihir penyucian hantaman tangan kosong.", 98000, 111, elemId=10, extra_info="1H; Holy Element; Set Biksu Cahaya (1/4)")
add_weapon("Padusan Cleansing Staff", 6, "T4", 0, 78, [0,0,0,0,78,20,0,0], "<INT: +12>\n<VIT: +5>\n<MDF: +20>\n<NUSV Set: Biksu Cahaya>\n<NUSV Rarity: Epic>", "Tongkat kayu ziarah pemancar energi suci pembersih racun sekutu.", 102000, 129, elemId=3, extra_info="1H; Water/Holy; Set Biksu Cahaya (1/4)")

# Sayap Garuda (T4)
add_weapon("Jatayu Aerial Lance", 4, "T4", 82, 0, [0,0,82,0,0,0,5,0], "<DEX: +9>\n<AGI: +8>\n<Action Speed: +5>\n<NUSV Set: Sayap Garuda>\n<NUSV Rarity: Epic>", "Tombak ksatria langit penusuk kilat dari ketinggian angkasa.", 105000, 117, elemId=5, extra_info="1H; Wind Element; Set Sayap Garuda (1/5)")
add_weapon("Garuda Stormwind Bow", 8, "T4", 86, 0, None, "<DEX: +12>\n<AGI: +7>\n<Ranged>\n<Hit Rate: +15%>\n<NUSV Set: Sayap Garuda>\n<NUSV Rarity: Epic>", "Busur sayap emas pelepas anak panah badai tanpa pernah meleset.", 108000, 195, is_2h=True, extra_info="2H; <Ranged>; Set Sayap Garuda (1/5)")
add_weapon("Garuda Golden Talons", 3, "T4", 74, 0, None, "<STR: +7>\n<AGI: +10>\n<NUSV Set: Sayap Garuda>\n<NUSV Rarity: Epic>", "Cakar logam emas pencabik sayap dan tameng pasukan musuh.", 96000, 111, extra_info="1H; Set Sayap Garuda (1/5)")

# Senopati Prabha (T5)
add_weapon("Dawn Greatblade", 1, "T5", 152, 0, [0,0,152,0,0,0,0,0], "<STR: +16>\n<VIT: +8>\n<Critical Damage: +20%>\n<NUSV Set: Senopati Prabha>\n<NUSV Rarity: Legendary>", "Pedang tebas fajar suci penebas legiun iblis Raksamala.", 480000, 106, is_2h=True, elemId=10, extra_info="2H; Holy Element; Set Senopati Prabha (1/5)")
add_weapon("Sunlit Solarius Sword", 2, "T5", 120, 40, [0,0,120,0,40,0,0,0], "<STR: +12>\n<INT: +8>\n<NUSV Set: Senopati Prabha>\n<NUSV Rarity: Legendary>", "Pedang kesatria matahari pengikis tabir kegelapan dan kutukan.", 450000, 100, elemId=10, extra_info="1H; Holy Element; Set Senopati Prabha (1/5)")

# Pawiyatan Prabha Suci (T5)
add_weapon("Staff of Prabha Suci", 6, "T5", 0, 115, [0,100,0,0,115,35,0,0], "<INT: +18>\n<Max MP: +100>\n<MDF: +35>\n<Element Amplify Holy: +25%>\n<NUSV Set: Prabha Suci>\n<NUSV Rarity: Legendary>", "Tongkat pusaka akademi pemanggil keajaiban pemulihan tanpa tanding.", 460000, 130, elemId=10, extra_info="1H; Holy Element; Set Prabha Suci (1/4)")
add_weapon("Avesari Holy Rune", 7, "T5", 0, 120, [0,0,0,0,120,0,0,10], "<INT: +18>\n<LUK: +10>\n<NUSV Set: Prabha Suci>\n<NUSV Rarity: Legendary>", "Batu rune suci tertua pemancar cahaya fajar pemusnah kegelapan.", 470000, 191, elemId=10, extra_info="1H; Holy Element; Set Prabha Suci (1/4)")

# Kerajaan Drahkthar (T5)
add_weapon("Drahkthar Bloodblade", 2, "T5", 125, 0, [0,0,125,0,0,0,0,8], "<STR: +14>\n<LUK: +8>\n<NUSV Set: Drahkthar>\n<NUSV Rarity: Legendary>", "Bilah pedang terkutuk haus darah pemulih luka raga sang pemilik.", 460000, 100, elemId=11, extra_info="1H; Dark Element; Set Drahkthar (1/5)")
add_weapon("Sangrahal Executioner", 5, "T5", 138, 0, None, "<STR: +18>\n<Critical Damage: +25%>\n<NUSV Set: Drahkthar>\n<NUSV Rarity: Legendary>", "Kapak algojo sang raja iblis pemenggal musuh yang sekarat.", 490000, 124, elemId=11, extra_info="1H; Dark Element; Set Drahkthar (1/5)")
add_weapon("Drahkthar Sin Rune", 7, "T5", 0, 122, [0,0,0,0,122,0,0,12], "<INT: +18>\n<LUK: +12>\n<NUSV Set: Drahkthar>\n<NUSV Rarity: Legendary>", "Batu rune 7 dosa penghisap darah caster demi ledakan sihir neraka.", 480000, 187, elemId=11, extra_info="1H; Dark Element; Set Drahkthar (1/5)")

# Tatanan Ilusi Uru (T5)
add_weapon("Uru Mirror Staff", 6, "T5", 0, 112, [0,0,0,0,112,40,0,10], "<INT: +18>\n<LUK: +10>\n<MDF: +40>\n<NUSV Set: Ilusi Uru>\n<NUSV Rarity: Legendary>", "Tongkat cermin purba pemantul kembali serangan sihir ke pengirimnya.", 450000, 130, extra_info="1H; Magic Reflection 20%; Set Ilusi Uru (1/3)")
add_weapon("Thalantira Void Rune", 7, "T5", 0, 124, [0,0,0,0,124,0,0,12], "<INT: +20>\n<LUK: +12>\n<True Damage Boost: +25%>\n<NUSV Set: Ilusi Uru>\n<NUSV Rarity: Legendary>", "Batu rune jurang Void penembus segala ilusi dan tameng pertahanan.", 490000, 188, elemId=1, extra_info="1H; True Damage; Set Ilusi Uru (1/3)")

# -------------------------------------------------------------
# APEX WEAPONS (Tabel Puncak / Mythic)
# -------------------------------------------------------------
add_weapon("Agnivara, Sunforged Greatblade", 1, "APEX", 210, 0, [0,0,210,0,0,0,0,0], "<STR: +24>\n<VIT: +8>\n<Max SP: +60>\n<Critical Damage: +25%>\n<NUSV Rarity: Mythic>", "Pedang matahari purba berbilah kobaran surya pencipta semesta.", 0, 107, is_2h=True, elemId=2, extra_info="2H; Fire Element; Solar Flare Ignition")
add_weapon("Avespati, Blade of First Dawn", 2, "APEX", 168, 60, [0,0,168,0,60,0,0,0], "<STR: +18>\n<INT: +10>\n<VIT: +8>\n<Critical Damage: +20%>\n<NUSV Rarity: Mythic>", "Bilah suci fajar pertama anugerah pelindung tertinggi Avalerion.", 0, 101, elemId=10, extra_info="1H; Holy Element; Pure Light Cleansing")
add_weapon("Vajra Asura Fists", 3, "APEX", 152, 0, None, "<STR: +16>\n<AGI: +18>\n<Max SP: +35>\n<Critical Damage: +25%>\n<NUSV Rarity: Mythic>", "Senjata tinju petir dewata pencipta berondongan pukulan asura.", 0, 113, elemId=6, extra_info="1H; Thunder Element; Asura Barrage +2 Hits")
add_weapon("Gungnir of the Sky Realm", 4, "APEX", 160, 0, None, "<STR: +18>\n<DEX: +14>\n<Critical Damage: +20%>\n<Hit Rate: +100%>\n<NUSV Rarity: Mythic>", "Tombak angkasa pembidik takdir yang mustahil luput dari sasaran.", 0, 119, extra_info="1H; Unavoidable Strike (Hit Rate 100%)")
add_weapon("Raksasa Bloodcleaver", 5, "APEX", 188, 0, [100,0,188,0,0,0,0,0], "<STR: +26>\n<Max HP: +100>\n<Critical Damage: +40%>\n<NUSV Rarity: Mythic>", "Kapak haus darah raksasa penelan jiwa setiap makhluk yang ditebasnya.", 0, 125, elemId=11, extra_info="1H; Dark Element; Life Leech 15%")
add_weapon("Maharuha World Branch", 6, "APEX", 0, 156, [0,150,0,0,156,50,0,0], "<INT: +24>\n<VIT: +10>\n<Max MP: +150>\n<Element Amplify All: +25%>\n<NUSV Rarity: Mythic>", "Cabang suci Pohon Dunia Maharuha penyatu seluruh elemen kehidupan.", 0, 131, extra_info="1H; All Elemental Damage +25%")
add_weapon("Time Rune", 7, "APEX", 0, 175, [0,0,0,0,175,0,12,12], "<INT: +24>\n<AGI: +12>\n<LUK: +12>\n<Signature: Chronos Control>\n<NUSV Rarity: Mythic>", "Artefak sang waktu Kala Laksana pengendali aliran masa lalu dan depan.", 0, 187, elemId=1, extra_info="1H; Chronos Control (Manipulasi Waktu & Giliran)")
add_weapon("Garuda Sky Piercer", 8, "APEX", 168, 0, [0,0,168,0,0,0,10,0], "<DEX: +24>\n<AGI: +10>\n<Critical Damage: +25%>\n<Ranged>\n<Armor Penetration: +35%>\n<NUSV Rarity: Mythic>", "Busur dewa elang kencana pelontar panah penembus cakrawala langit.", 0, 197, is_2h=True, elemId=5, extra_info="2H; Wind Element; <Ranged>; Armor Piercing +35%")
add_weapon("Volley of Retribution", 9, "APEX", 178, 0, None, "<DEX: +18>\n<STR: +10>\n<Max SP: +30>\n<Ranged>\n<NUSV Rarity: Mythic>", "Busur silang pembalasan dewa penabur badai baut kehancuran.", 0, 203, extra_info="1H; <Ranged>; Multi-Shot Volley")
add_weapon("Shadow Fang of Kala", 10, "APEX", 142, 0, [0,0,142,0,0,0,14,0], "<DEX: +18>\n<AGI: +14>\n<Critical Damage: +30%>\n<Finesse>\n<NUSV Rarity: Mythic>", "Taring bayangan sang waktu pemutus benang kehidupan seketika.", 0, 209, elemId=11, extra_info="1H; <Finesse>; Instant Kill 5%")

print(f"Total Weapons generated: {len(weapons_data) - 1}")

# -------------------------------------------------------------
# ARMOR DEFINITIONS
# -------------------------------------------------------------
armors_data = [None] # 1-indexed

atype_names = {
    1: "Basic Clothes",
    2: "Magic Robe",
    3: "Light Armor",
    4: "Heavy Armor",
    5: "Light Shield",
    6: "Heavy Shield"
}

etype_names = {
    2: "Secondary Weapon (Shield)",
    3: "Helm",
    4: "Armor (Body)",
    5: "Boots",
    6: "Accessory",
    7: "Relic"
}

def add_armor(name, etypeId, atypeId, tier_str, def_val, mdf_val, params_override, note, desc, price, iconIndex, extra_info=""):
    aid = len(armors_data)
    params = [0, 0, 0, def_val, 0, mdf_val, 0, 0]
    if params_override:
        params = params_override
        
    traits = []
    
    # Tag for Relic test compatibility
    if etypeId == 7 and "<NUSV Equip Slot: Relic>" not in note:
        note = "<NUSV Equip Slot: Relic>\n" + note
        
    item = {
        "id": aid,
        "atypeId": atypeId,
        "description": desc,
        "etypeId": etypeId,
        "traits": traits,
        "iconIndex": iconIndex,
        "name": name,
        "note": note.strip(),
        "params": params,
        "price": price,
        "_meta": {
            "tier": tier_str,
            "etypeId": etypeId,
            "atypeId": atypeId,
            "def_val": def_val,
            "mdf_val": mdf_val,
            "extra_info": extra_info
        }
    }
    armors_data.append(item)
    return aid

print("Building Armors database...")

# 1. Base Heavy Armor (etypeId: 4, atypeId: 4)
add_armor("Iron Plate", 4, 4, "T1", 14, 0, None, "<VIT: +2>\n<STR: +1>\n<Max SP: +10>\n<Action Speed: -1>\n<NUSV Rarity: Common>", "Baju zirah pelat besi berat pelindung dada garis depan.", 2400, 135, extra_info="Action Speed -1")
add_armor("Steel Plate", 4, 4, "T2", 24, 0, None, "<VIT: +4>\n<STR: +2>\n<Max SP: +20>\n<Action Speed: -2>\n<NUSV Rarity: Uncommon>", "Zirah baja tempaan utuh penahan benturan senjata tajam.", 9500, 136, extra_info="Action Speed -2")
add_armor("Silver Plate", 4, 4, "T3", 38, 0, None, "<VIT: +7>\n<STR: +3>\n<Max SP: +30>\n<Action Speed: -2>\n<NUSV Rarity: Rare>", "Baju zirah lempeng perak pelindung dari sihir kegelapan.", 32000, 137, extra_info="Action Speed -2; Dark Resistance +15%")
add_armor("Mithril Plate", 4, 4, "T4", 58, 0, None, "<VIT: +11>\n<STR: +5>\n<Max SP: +45>\n<NUSV Rarity: Epic>", "Baju zirah mithril yang sangat tangguh namun ringan dipakai.", 110000, 138, extra_info="Tanpa penalti Action Speed")
add_armor("Adamantite Warplate", 4, 4, "T5", 84, 0, None, "<VIT: +16>\n<STR: +7>\n<Max SP: +60>\n<Physical Damage Reduction: +8%>\n<NUSV Rarity: Legendary>", "Zirah perang adamantite benteng berjalan tak tertembus.", 480000, 139, extra_info="Physical Damage Reduction +8%")

# 2. Base Light Armor (etypeId: 4, atypeId: 3)
add_armor("Leather Vest", 4, 3, "T1", 9, 0, None, "<AGI: +1>\n<DEX: +1>\n<Evasion: +2%>\n<NUSV Rarity: Common>", "Rompi kulit binatang samakan sederhana penjaga kelincahan.", 2100, 140, extra_info="Evasion +2%")
add_armor("Hard Leather Vest", 4, 3, "T2", 16, 0, None, "<AGI: +3>\n<DEX: +2>\n<Evasion: +3%>\n<NUSV Rarity: Uncommon>", "Baju kulit tebal berlapis paku keling untuk perlindungan ekstra.", 8800, 141, extra_info="Evasion +3%")
add_armor("Beast Hidecoat", 4, 3, "T3", 26, 5, [0,0,0,26,0,5,0,0], "<AGI: +5>\n<DEX: +3>\n<MDF: +5>\n<Evasion: +5%>\n<NUSV Rarity: Rare>", "Mantel kulit monster liar yang tahan tebasan dan cuaca dingin.", 29000, 142, extra_info="Evasion +5%; Frost Resistance +10%")
add_armor("Drake Scale Vest", 4, 3, "T4", 40, 10, [0,0,0,40,0,10,0,0], "<AGI: +8>\n<DEX: +5>\n<MDF: +10>\n<Evasion: +7%>\n<NUSV Rarity: Epic>", "Rompi sisik naga muda berdaya lentur dan tahan unsur elemen.", 98000, 143, extra_info="Evasion +7%; Fire Resistance +15%")
add_armor("Dragon Carapace", 4, 3, "T5", 60, 18, [0,0,0,60,0,18,4,0], "<AGI: +12>\n<DEX: +7>\n<MDF: +18>\n<Evasion: +10%>\n<Action Speed: +4>\n<NUSV Rarity: Legendary>", "Baju pelindung karapas naga purba yang sangat ringan dan ulet.", 440000, 144, extra_info="Evasion +10%; Action Speed +4")

# 3. Base Magic Robe (etypeId: 4, atypeId: 2)
add_armor("Cotton Robe", 4, 2, "T1", 5, 12, [0,15,0,5,0,12,0,0], "<INT: +2>\n<Max MP: +15>\n<MRG Plus: +0.5%>\n<NUSV Rarity: Common>", "Jubah katun halus penenang pikiran murid sekolah sihir.", 2000, 145, extra_info="MP Regen +0.5%")
add_armor("Wool Robe", 4, 2, "T2", 9, 22, [0,30,0,9,0,22,0,0], "<INT: +4>\n<Max MP: +30>\n<MRG Plus: +1.0%>\n<NUSV Rarity: Uncommon>", "Jubah tenun wol tebal peredam hawa sihir musuh.", 8500, 146, extra_info="MP Regen +1.0%")
add_armor("Silk Robe", 4, 2, "T3", 15, 36, [0,50,0,15,6,36,0,0], "<INT: +7>\n<Max MP: +50>\n<MAT: +6>\n<MRG Plus: +1.5%>\n<NUSV Rarity: Rare>", "Jubah sutra bermotif mistis yang memperluas kapasitas Mana.", 28000, 147, extra_info="MP Regen +1.5%")
add_armor("Spirit Silk Robe", 4, 2, "T4", 23, 54, [0,75,0,23,12,54,0,0], "<INT: +11>\n<Max MP: +75>\n<MAT: +12>\n<Magic Damage Reduction: +8%>\n<NUSV Rarity: Epic>", "Jubah sutra roh bercahaya redup penangkal serangan mantra.", 95000, 148, extra_info="Magic Damage Reduction +8%")
add_armor("Astral Robe", 4, 2, "T5", 34, 78, [0,110,0,34,20,78,0,0], "<INT: +16>\n<Max MP: +110>\n<MAT: +20>\n<Magic Damage Reduction: +15%>\n<NUSV Rarity: Legendary>", "Jubah konstelasi bintang penyalur energi kosmik agung.", 430000, 149, extra_info="Magic Damage Reduction +15%")

# 4. Base Light Shields (etypeId: 2, atypeId: 5)
add_armor("Wooden Buckler", 2, 5, "T1", 4, 0, None, "<VIT: +1>\n<Guard Efficiency: +10%>\n<Evasion: +2%>\n<NUSV Rarity: Common>", "Perisai bundar kayu ringan untuk menangkis sabetan cepat.", 1500, 128, extra_info="Guard Efficiency +10%; Evasion +2%")
add_armor("Iron Buckler", 2, 5, "T2", 8, 0, None, "<VIT: +2>\n<Guard Efficiency: +15%>\n<Evasion: +3%>\n<NUSV Rarity: Uncommon>", "Tameng bundar besi tempa penepis proyektil dan senjata tajam.", 6000, 129, extra_info="Guard Efficiency +15%; Evasion +3%")
add_armor("Steel Kite Shield", 2, 5, "T3", 14, 0, None, "<VIT: +4>\n<Guard Efficiency: +20%>\n<Evasion: +4%>\n<NUSV Rarity: Rare>", "Tameng layang-layang baja pelindung torso dan bahu.", 20000, 130, extra_info="Guard Efficiency +20%; Evasion +4%")
add_armor("Mithril Wardshield", 2, 5, "T4", 22, 0, [0,0,0,22,0,0,2,0], "<VIT: +7>\n<AGI: +2>\n<Guard Efficiency: +25%>\n<Evasion: +5%>\n<NUSV Rarity: Epic>", "Tameng mithril peredam benturan tanpa membebani pergelangan tangan.", 70000, 131, extra_info="Guard Efficiency +25%; Evasion +5%")
add_armor("Adamantite Shield", 2, 5, "T5", 32, 0, [0,0,0,32,0,0,3,0], "<VIT: +10>\n<AGI: +3>\n<Guard Efficiency: +35%>\n<Evasion: +7%>\n<NUSV Rarity: Legendary>", "Tameng adamantite pemantul tebasan senjata berat.", 300000, 132, extra_info="Guard Efficiency +35%; Evasion +7%")

# 5. Base Heavy Shields (etypeId: 2, atypeId: 6)
add_armor("Iron Tower Shield", 2, 6, "T1", 8, 2, None, "<VIT: +2>\n<STR: +1>\n<Guard Efficiency: +25%>\n<NUSV Rarity: Common>", "Tameng menara besi besar penutup seluruh badan.", 2000, 132, extra_info="Guard Efficiency +25%; Cover Chance 10%")
add_armor("Steel Tower Shield", 2, 6, "T2", 16, 4, None, "<VIT: +4>\n<STR: +2>\n<Guard Efficiency: +35%>\n<NUSV Rarity: Uncommon>", "Tameng baja kokoh dinding pertahanan barisan zirah berat.", 8000, 133, extra_info="Guard Efficiency +35%; Cover Chance 15%")
add_armor("Silver Bulwark", 2, 6, "T3", 26, 8, None, "<VIT: +7>\n<STR: +3>\n<Guard Efficiency: +45%>\n<NUSV Rarity: Rare>", "Perisai besar bersepuh perak peredam sihir kegelapan.", 26000, 134, extra_info="Guard Efficiency +45%; Cover Chance 20%")
add_armor("Mithril Aegis", 2, 6, "T4", 40, 14, None, "<VIT: +11>\n<STR: +4>\n<Guard Efficiency: +55%>\n<NUSV Rarity: Epic>", "Tameng aegis mithril benteng pelindung rekan di belakangnya.", 90000, 133, extra_info="Guard Efficiency +55%; Cover Chance 25%")
add_armor("Adamantite Bastion", 2, 6, "T5", 58, 22, None, "<VIT: +16>\n<STR: +6>\n<Max SP: +30>\n<Guard Efficiency: +70%>\n<NUSV Rarity: Legendary>", "Bastion adamantite dinding pertahanan absolut tak tergoyahkan.", 380000, 134, extra_info="Guard Efficiency +70%; Cover Chance 30%")

# 6. Base Heavy Helms (etypeId: 3, atypeId: 4)
add_armor("Iron Helm", 3, 4, "T1", 3, 0, None, "<VIT: +1>\n<STR: +1>\n<NUSV Rarity: Common>", "Helm besi pelindung kepala prajurit infanteri.", 1200, 150, extra_info="Head Armor")
add_armor("Steel Helm", 3, 4, "T2", 6, 0, None, "<VIT: +2>\n<STR: +1>\n<NUSV Rarity: Uncommon>", "Helm baja tertutup dengan pelindung hidung dan pipi.", 5000, 151, extra_info="Head Armor")
add_armor("Silver Helm", 3, 4, "T3", 10, 3, None, "<VIT: +4>\n<STR: +2>\n<NUSV Rarity: Rare>", "Helm ksatria perak penolak pengaruh kutukan mental.", 18000, 152, extra_info="Head Armor; Mental Resistance +10%")
add_armor("Mithril Helm", 3, 4, "T4", 15, 5, None, "<VIT: +6>\n<STR: +3>\n<NUSV Rarity: Epic>", "Pelindung kepala mithril berbobot ringan berdaya redam tinggi.", 60000, 153, extra_info="Head Armor")
add_armor("Adamantite Helm", 3, 4, "T5", 22, 8, None, "<VIT: +9>\n<STR: +5>\n<Physical Damage Reduction: +4%>\n<NUSV Rarity: Legendary>", "Helm perang adamantite kebal retakan benturan tumpul.", 250000, 154, extra_info="Physical Damage Reduction +4%")

# 7. Base Light Caps (etypeId: 3, atypeId: 3)
add_armor("Leather Cap", 3, 3, "T1", 2, 0, None, "<AGI: +1>\n<DEX: +1>\n<Evasion: +1%>\n<NUSV Rarity: Common>", "Topi kulit sederhana pelindung kepala dari panas dan ranting.", 1000, 155, extra_info="Evasion +1%")
add_armor("Hard Leather Cap", 3, 3, "T2", 4, 0, None, "<AGI: +2>\n<DEX: +1>\n<Evasion: +2%>\n<NUSV Rarity: Uncommon>", "Penutup kepala kulit tebal pembantu fokus pandangan pemburu.", 4500, 156, extra_info="Evasion +2%")
add_armor("Beast Hide Cap", 3, 3, "T3", 7, 0, None, "<AGI: +3>\n<DEX: +2>\n<Evasion: +3%>\n<NUSV Rarity: Rare>", "Topi bulu hewan buas penajam naluri pendengaran di hutan.", 16000, 157, extra_info="Evasion +3%")
add_armor("Drake Cap", 3, 3, "T4", 11, 0, [0,0,0,11,0,0,1,0], "<AGI: +5>\n<DEX: +3>\n<Evasion: +4%>\n<Action Speed: +1>\n<NUSV Rarity: Epic>", "Tudung sisik naga lentur penunjang manuver akrobatik.", 55000, 156, extra_info="Evasion +4%; Action Speed +1")
add_armor("Dragon Crest", 3, 3, "T5", 16, 0, [0,0,0,16,0,0,2,0], "<AGI: +7>\n<DEX: +5>\n<Evasion: +6%>\n<Action Speed: +2>\n<NUSV Rarity: Legendary>", "Mahkota sisik naga agung lambang penguasa rimba lincah.", 230000, 157, extra_info="Evasion +6%; Action Speed +2")

# 8. Base Magic Hoods (etypeId: 3, atypeId: 2)
add_armor("Linen Hood", 3, 2, "T1", 0, 3, [0,8,0,0,0,3,0,0], "<INT: +1>\n<Max MP: +8>\n<NUSV Rarity: Common>", "Tudung kepala linen penyejuk pikiran praktisi sihir pemula.", 1000, 158, extra_info="Head Armor")
add_armor("Wool Hood", 3, 2, "T2", 0, 6, [0,16,0,0,0,6,0,0], "<INT: +2>\n<Max MP: +16>\n<NUSV Rarity: Uncommon>", "Tudung wol tenun pengumpul konsentrasi meditasi energi batin.", 4500, 159, extra_info="Head Armor")
add_armor("Silk Hood", 3, 2, "T3", 0, 10, [0,25,0,0,2,10,0,0], "<INT: +4>\n<Max MP: +25>\n<MAT: +2>\n<NUSV Rarity: Rare>", "Tudung sutra bersulam benang perak penampung cadangan Mana.", 16000, 160, extra_info="Head Armor")
add_armor("Spirit Circlet", 3, 2, "T4", 0, 15, [0,40,0,0,5,15,0,0], "<INT: +6>\n<Max MP: +40>\n<MAT: +5>\n<NUSV Rarity: Epic>", "Mahkota lingkaran perak pemurni aliran mantra ke otak.", 55000, 158, extra_info="Head Armor")
add_armor("Astral Crown", 3, 2, "T5", 0, 22, [0,60,0,0,8,22,0,0], "<INT: +9>\n<Max MP: +60>\n<MAT: +8>\n<NUSV Rarity: Legendary>", "Mahkota bintang permata pembuka persepsi sihir kosmis agung.", 230000, 159, extra_info="Head Armor")

# 9. Base Heavy Greaves (etypeId: 5, atypeId: 4)
add_armor("Iron Greaves", 5, 4, "T1", 3, 0, None, "<VIT: +1>\n<NUSV Rarity: Common>", "Pelindung tulang kering dari lempeng besi sederhana.", 1200, 170, extra_info="Boots/Greaves")
add_armor("Steel Greaves", 5, 4, "T2", 6, 0, None, "<VIT: +2>\n<NUSV Rarity: Uncommon>", "Sepatu pelindung kaki baja penopang kuda-kuda bertahan.", 5000, 171, extra_info="Boots/Greaves")
add_armor("Silver Greaves", 5, 4, "T3", 10, 2, None, "<VIT: +4>\n<STR: +1>\n<NUSV Rarity: Rare>", "Greaves perak yang memancarkan kestabilan pijakan di tanah.", 18000, 172, extra_info="Boots/Greaves")
add_armor("Mithril Greaves", 5, 4, "T4", 15, 4, None, "<VIT: +6>\n<STR: +2>\n<NUSV Rarity: Epic>", "Pelindung kaki mithril kokoh yang tidak memperlambat lari.", 60000, 173, extra_info="Boots/Greaves")
add_armor("Adamantite Greaves", 5, 4, "T5", 22, 6, None, "<VIT: +9>\n<STR: +4>\n<NUSV Rarity: Legendary>", "Sepatu pelat adamantite penancap pijakan tak tergoyahkan.", 250000, 174, extra_info="Boots/Greaves")

# 10. Base Light Boots (etypeId: 5, atypeId: 3)
add_armor("Leather Boots", 5, 3, "T1", 2, 0, [0,0,0,2,0,0,1,0], "<AGI: +1>\n<Action Speed: +1>\n<NUSV Rarity: Common>", "Sepatu bot kulit bersol empuk untuk melangkah tanpa derap.", 1000, 170, extra_info="Action Speed +1")
add_armor("Hard Leather Boots", 5, 3, "T2", 4, 0, [0,0,0,4,0,0,2,0], "<AGI: +2>\n<Action Speed: +1>\n<Evasion: +1%>\n<NUSV Rarity: Uncommon>", "Sepatu bot kulit tebal penjelajah medan berbatu terjal.", 4500, 171, extra_info="Action Speed +1; Evasion +1%")
add_armor("Beast Boots", 5, 3, "T3", 7, 0, [0,0,0,7,0,0,4,0], "<AGI: +3>\n<DEX: +1>\n<Action Speed: +2>\n<Evasion: +2%>\n<NUSV Rarity: Rare>", "Sepatu kulit monster pencakar yang memberi cengkeraman kokoh.", 16000, 172, extra_info="Action Speed +2; Evasion +2%")
add_armor("Drake Boots", 5, 3, "T4", 11, 0, [0,0,0,11,0,0,6,0], "<AGI: +5>\n<DEX: +2>\n<Action Speed: +3>\n<Evasion: +3%>\n<NUSV Rarity: Epic>", "Sepatu sisik naga berdaya tolak tinggi untuk lompatan gesit.", 55000, 173, extra_info="Action Speed +3; Evasion +3%")
add_armor("Dragon Striders", 5, 3, "T5", 16, 0, [0,0,0,16,0,0,9,0], "<AGI: +7>\n<DEX: +4>\n<Action Speed: +4>\n<Evasion: +5%>\n<NUSV Rarity: Legendary>", "Sepatu bot legendaris pelari angin berkecepatan bayangan.", 230000, 174, extra_info="Action Speed +4; Evasion +5%")

# 11. Base Magic Shoes (etypeId: 5, atypeId: 2)
add_armor("Linen Shoes", 5, 2, "T1", 0, 2, [0,0,0,0,0,2,1,0], "<INT: +1>\n<MRG Plus: +0.2%>\n<NUSV Rarity: Common>", "Sandal kain ringan penyerap hawa dingin tanah saat merapal.", 1000, 170, extra_info="MP Regen +0.2%")
add_armor("Wool Shoes", 5, 2, "T2", 0, 5, [0,0,0,0,0,5,2,0], "<INT: +1>\n<AGI: +1>\n<MRG Plus: +0.4%>\n<NUSV Rarity: Uncommon>", "Sepatu wol berinsulasi magis penjaga keseimbangan fokus.", 4500, 171, extra_info="MP Regen +0.4%")
add_armor("Silk Slippers", 5, 2, "T3", 0, 8, [0,0,0,0,0,8,3,0], "<INT: +2>\n<AGI: +2>\n<MRG Plus: +0.6%>\n<NUSV Rarity: Rare>", "Selop sutra bersulam rune pengalir Mana dari tanah ke tubuh.", 16000, 172, extra_info="MP Regen +0.6%")
add_armor("Spirit Treads", 5, 2, "T4", 0, 12, [0,0,0,0,0,12,5,0], "<INT: +4>\n<AGI: +3>\n<Action Speed: +2>\n<NUSV Rarity: Epic>", "Sepatu arwah yang melangkah tanpa menyentuh debu tanah.", 55000, 173, extra_info="Action Speed +2")
add_armor("Astral Sandals", 5, 2, "T5", 0, 18, [0,0,0,0,0,18,7,0], "<INT: +6>\n<AGI: +5>\n<Action Speed: +3>\n<NUSV Rarity: Legendary>", "Sandal kosmik pembuat pemakainya melayang di atas jebakan.", 230000, 174, extra_info="Action Speed +3")

# 12. Base Accessories (etypeId: 6, atypeId: 1)
add_armor("Ruby Ring", 6, 1, "T1", 0, 0, [0,0,3,0,0,0,0,0], "<STR: +3>\n<NUSV Rarity: Common>", "Cincin permata delima peniup kobaran daya serang fisik.", 2500, 220, extra_info="Physical Boost")
add_armor("Sapphire Ring", 6, 1, "T1", 0, 0, [0,0,0,0,3,0,0,0], "<INT: +3>\n<NUSV Rarity: Common>", "Cincin safir biru penyejuk dan penguat konsentrasi sihir.", 2500, 221, extra_info="Magic Boost")
add_armor("Emerald Ring", 6, 1, "T1", 0, 0, None, "<DEX: +3>\n<Hit Rate: +5%>\n<Critical Rate: +2%>\n<NUSV Rarity: Common>", "Cincin zamrud hijau penajam akurasi bidikan dan kejelian.", 2500, 222, extra_info="Hit +5%; Crit +2%")
add_armor("Topaz Ring", 6, 1, "T1", 3, 0, [50,0,0,3,0,0,0,0], "<VIT: +3>\n<NUSV Rarity: Common>", "Cincin topaz kuning pengeras ketahanan raga dan daya tahan tubuh.", 2500, 223, extra_info="Defense Boost")
add_armor("Amethyst Ring", 6, 1, "T1", 0, 0, [0,0,0,0,0,0,3,0], "<AGI: +3>\n<Evasion: +3%>\n<NUSV Rarity: Common>", "Cincin kecubung ungu pemacu refleks dan kecepatan giliran.", 2500, 224, extra_info="Evasion +3%")
add_armor("Diamond Ring", 6, 1, "T1", 0, 0, None, "<LUK: +3>\n<Critical Rate: +5%>\n<NUSV Rarity: Common>", "Cincin berlian murni pemikat keberuntungan dan titik vital.", 2500, 225, extra_info="Crit +5%")
add_armor("Warrior Pendant", 6, 1, "T2", 0, 0, [30,0,0,0,0,0,0,0], "<STR: +2>\n<VIT: +2>\n<Max SP: +25>\n<NUSV Rarity: Uncommon>", "Liontin perunggu ksatria penambah cadangan stamina tempur.", 8000, 226, extra_info="Max SP +25")
add_armor("Mage Pendant", 6, 1, "T2", 0, 5, [0,25,0,0,0,5,0,0], "<INT: +2>\n<MDF: +5>\n<Max MP: +25>\n<NUSV Rarity: Uncommon>", "Jimat perak penyihir pelindung dan penambah kapasitas Mana.", 8000, 227, extra_info="Max MP +25")
add_armor("Scout Talisman", 6, 1, "T2", 0, 0, [0,0,0,0,0,0,3,0], "<DEX: +2>\n<AGI: +2>\n<Action Speed: +2>\n<NUSV Rarity: Uncommon>", "Talisman bulu elang pemasti langkah cepat pengintai.", 8000, 228, extra_info="Action Speed +2")
add_armor("Guardian Charm", 6, 1, "T2", 4, 0, None, "<VIT: +4>\n<Guard Efficiency: +15%>\n<NUSV Rarity: Uncommon>", "Jimat perisai kecil pelipatganda ketahanan saat aksi bertahan.", 8000, 229, extra_info="Guard Efficiency +15%")

# -------------------------------------------------------------
# FACTION ARMORS, SHIELDS, ACCESSORIES, & RELICS
# -------------------------------------------------------------
# Mandalagiri (T1)
add_armor("Mandalagiri Guard Helm", 3, 4, "T1", 4, 0, None, "<VIT: +1>\n<STR: +1>\n<NUSV Set: Mandalagiri>\n<NUSV Rarity: Common>", "Helm prajurit akademi militer Mandala beremblem gunung.", 1300, 150, extra_info="Head Armor; Set Mandalagiri (1/5)")
add_armor("Mandalagiri Steel Brigandine", 4, 1, "T1", 12, 0, [15,0,0,12,0,0,-1,0], "<VIT: +2>\n<STR: +1>\n<Max SP: +10>\n<Action Speed: -1>\n<NUSV Set: Mandalagiri>\n<NUSV Rarity: Common>", "Baju zirah lempeng baja tempaan standar garnisun Mandala.", 2600, 135, extra_info="Body Armor; Set Mandalagiri (1/5)")
add_armor("Mandalagiri Iron Greaves", 5, 4, "T1", 4, 0, None, "<VIT: +1>\n<NUSV Set: Mandalagiri>\n<NUSV Rarity: Common>", "Pelindung kaki besi kokoh penopang dinding pertahanan ksatria.", 1300, 170, extra_info="Boots; Set Mandalagiri (1/5)")
add_armor("Mandalagiri Crest Shield", 2, 5, "T1", 6, 0, None, "<VIT: +1>\n<Guard Efficiency: +15%>\n<Evasion: +2%>\n<NUSV Set: Mandalagiri>\n<NUSV Rarity: Common>", "Tameng lambang kerajaan penahan gempuran garis depan.", 1600, 128, extra_info="Shield; Set Mandalagiri (1/5)")
add_armor("Mandalagiri Officer Insignia", 6, 1, "T1", 2, 0, None, "<VIT: +1>\n<NUSV Set: Mandalagiri>\n<NUSV Rarity: Common>", "Lencana perwira Mandala pemancing perhatian musuh ke diri sendiri.", 2800, 226, extra_info="Accessory; Set Mandalagiri (1/5); Taunt Rate +15%")

# Loka Cakra (T2)
add_armor("Loka Cakra Scholar Hood", 3, 2, "T2", 0, 6, [0,15,0,0,0,6,0,0], "<INT: +3>\n<NUSV Set: Loka Cakra>\n<NUSV Rarity: Uncommon>", "Tudung cendekiawan periset teknologi pengalir energi hayat.", 4800, 159, extra_info="Head Armor; Set Loka Cakra (1/4)")
add_armor("Loka Cakra Research Robe", 4, 2, "T2", 8, 20, [0,30,0,8,0,20,0,0], "<INT: +4>\n<Max MP: +30>\n<Magic Damage Reduction: +5%>\n<NUSV Set: Loka Cakra>\n<NUSV Rarity: Uncommon>", "Jubah peneliti sihir berserat netralisir radiasi Mana.", 9200, 146, extra_info="Body Armor; Set Loka Cakra (1/4)")
add_armor("Loka Cakra Scholar Treads", 5, 2, "T2", 0, 4, [0,0,0,0,0,4,2,0], "<INT: +2>\n<AGI: +1>\n<NUSV Set: Loka Cakra>\n<NUSV Rarity: Uncommon>", "Alas kaki berinsulasi khusus lantai laboratorium sihir Loka Cakra.", 4800, 171, extra_info="Boots; Set Loka Cakra (1/4)")
add_armor("Ambang Hayat Stabilizer Ring", 6, 1, "T2", 0, 5, None, "<INT: +3>\n<VIT: +2>\n<NUSV Set: Loka Cakra>\n<NUSV Rarity: Uncommon>", "Cincin pengaman ciptaan periset agar tubuh tak mati saat kehabisan MP.", 8500, 221, extra_info="Accessory; Set Loka Cakra (1/4); Anti-Backfire")

# Cakrawala Outcast (T2)
add_armor("Outcast Desert Cowl", 3, 3, "T2", 3, 0, None, "<AGI: +2>\n<DEX: +1>\n<Evasion: +3%>\n<NUSV Set: Cakrawala Outcast>\n<NUSV Rarity: Uncommon>", "Kerudung penutup wajah penangkal badai pasir tajam Cakrawala.", 4600, 156, extra_info="Head Armor; Set Cakrawala (1/4)")
add_armor("Outcast Leather Jerkin", 4, 3, "T2", 16, 0, None, "<AGI: +4>\n<DEX: +2>\n<Evasion: +4%>\n<NUSV Set: Cakrawala Outcast>\n<NUSV Rarity: Uncommon>", "Baju kulit penyamun gurun yang sangat tipis namun liat.", 9000, 141, extra_info="Body Armor; Set Cakrawala (1/4)")
add_armor("Outcast Dune Striders", 5, 3, "T2", 3, 0, [0,0,0,3,0,0,4,0], "<AGI: +3>\n<LUK: +1>\n<Action Speed: +2>\n<NUSV Set: Cakrawala Outcast>\n<NUSV Rarity: Uncommon>", "Sepatu kulit pasir anti-amblas untuk penyergapan karavan kilat.", 4600, 171, extra_info="Boots; Set Cakrawala (1/4)")
add_armor("Scorpion Eye Charm", 6, 1, "T2", 0, 0, None, "<DEX: +2>\n<LUK: +3>\n<Critical Rate: +5%>\n<NUSV Set: Cakrawala Outcast>\n<NUSV Rarity: Uncommon>", "Jimat capit kalajengking pemandu serangan ke urat nadi musuh.", 8500, 222, extra_info="Accessory; Set Cakrawala (1/4)")

# Sylvana (T3)
add_armor("Sylvana Camouflage Robe", 4, 3, "T3", 26, 15, None, "<AGI: +6>\n<DEX: +4>\n<Evasion: +6%>\n<NUSV Set: Sylvana>\n<NUSV Rarity: Rare>", "Jubah tenun sutra jaring cahaya perak yang membaur dengan bayangan pohon.", 30000, 142, extra_info="Body Armor; Set Sylvana (1/4)")
add_armor("Sylvana Leafstriders", 5, 3, "T3", 6, 0, [0,0,0,6,0,0,6,0], "<AGI: +4>\n<DEX: +3>\n<Action Speed: +3>\n<NUSV Set: Sylvana>\n<NUSV Rarity: Rare>", "Sepatu bot daun sutra Asrivana yang melangkah tanpa mematahkan ranting.", 16000, 172, extra_info="Boots; Set Sylvana (1/4)")
add_armor("Sylvana Silverleaf Brooch", 6, 1, "T3", 0, 0, None, "<DEX: +4>\n<AGI: +4>\n<Evasion: +4%>\n<NUSV Set: Sylvana>\n<NUSV Rarity: Rare>", "Bros daun perak Asrivana penyembunyikan hawa keberadaan pemakai.", 26000, 228, extra_info="Accessory; Set Sylvana (1/4)")

# Brahma-Kera Hanorok (T3)
add_armor("Brahma-Kera Wira Harness", 4, 3, "T3", 24, 0, [0,0,8,24,0,0,0,0], "<STR: +5>\n<AGI: +5>\n<Max SP: +25>\n<NUSV Set: Brahma-Kera>\n<NUSV Rarity: Rare>", "Sabuk kain lilit petarung tebing Hanorok penguat otot dada.", 29000, 141, extra_info="Body Armor; Set Brahma-Kera (1/4)")
add_armor("Prasasti Cliff Wraps", 5, 3, "T3", 5, 0, [0,0,0,5,0,0,6,0], "<AGI: +4>\n<STR: +3>\n<NUSV Set: Brahma-Kera>\n<NUSV Rarity: Rare>", "Lilitan kaki kain cakar penjaga kestabilan di bibir jurang terjal.", 16000, 172, extra_info="Boots; Set Brahma-Kera (1/4)")
add_armor("Prasasti Cakar Amulet", 6, 1, "T3", 0, 0, None, "<STR: +4>\n<LUK: +4>\n<Critical Damage: +15%>\n<NUSV Set: Brahma-Kera>\n<NUSV Rarity: Rare>", "Liontin lempeng batu bertorehkan teknik rahasia leluhur Karuhun.", 26000, 226, extra_info="Accessory; Set Brahma-Kera (1/4)")
add_armor("Scroll of Dharma-Wira", 7, 1, "T3", 2, 2, [0,0,2,2,2,2,2,2], "<STR: +3>\n<VIT: +3>\n<NUSV Set: Brahma-Kera>\n<NUSV Rarity: Rare>", "Gulungan taktik perang suci pemandu serangan balasan spontan.", 35000, 230, extra_info="Relic; Counter Chance +10%; Set Brahma-Kera (1/4)")

# Agnigarba Troliogoro (T3)
add_armor("Agnigarba Spiked Hornhelm", 3, 4, "T3", 10, 0, None, "<VIT: +4>\n<STR: +4>\n<NUSV Set: Agnigarba>\n<NUSV Rarity: Rare>", "Helm tanduk kambing gunung bertatahkan besi hitam karya Grok.", 18000, 151, extra_info="Head Armor; Set Agnigarba (1/5)")
add_armor("Agnigarba Forged Warplate", 4, 4, "T3", 40, 0, [60,0,0,40,0,0,-3,0], "<VIT: +8>\n<STR: +5>\n<Max SP: +35>\n<Action Speed: -3>\n<NUSV Set: Agnigarba>\n<NUSV Rarity: Rare>", "Zirah pelat tempaan tungku magma gua Agnigarba tahan lelehan lahar.", 33000, 137, extra_info="Body Armor; Fire Resistance +20%; Set Agnigarba (1/5)")
add_armor("Agnigarba Smelter Greaves", 5, 4, "T3", 9, 0, None, "<VIT: +4>\n<STR: +3>\n<NUSV Set: Agnigarba>\n<NUSV Rarity: Rare>", "Sepatu greaves pelebur besi tahan injakan bara batuan vulkanik.", 17000, 172, extra_info="Boots; Set Agnigarba (1/5)")
add_armor("Agnigarba Hearth Bulwark", 2, 6, "T3", 28, 8, None, "<VIT: +8>\n<STR: +3>\n<Guard Efficiency: +45%>\n<NUSV Set: Agnigarba>\n<NUSV Rarity: Rare>", "Tameng dinding tungku pemantul hawa panas dan sabetan senjata.", 26000, 134, extra_info="Shield; Set Agnigarba (1/5)")
add_armor("Troliogoro Cairn Totem", 6, 1, "T3", 6, 0, None, "<VIT: +5>\n<STR: +4>\n<Physical Damage Reduction: +5%>\n<NUSV Set: Agnigarba>\n<NUSV Rarity: Rare>", "Totem tumpukan batu suci penghormatan roh Vriskapala pelindung raga.", 27000, 229, extra_info="Accessory; Set Agnigarba (1/5)")

# Biksu Cahaya (T4)
add_armor("Biksu Cahaya Ascetic Robe", 4, 2, "T4", 22, 55, [0,70,0,22,0,55,0,0], "<INT: +10>\n<VIT: +6>\n<Max MP: +70>\n<NUSV Set: Biksu Cahaya>\n<NUSV Rarity: Epic>", "Jubah pertapa suci peziarah kuil Amarta penangkal segala kotoran batin.", 98000, 148, extra_info="Body Armor; Set Biksu Cahaya (1/4)")
add_armor("Biksu Linen Footwraps", 5, 2, "T4", 0, 12, [0,0,0,0,0,12,3,0], "<AGI: +6>\n<INT: +5>\n<Action Speed: +3>\n<Evasion: +5%>\n<NUSV Set: Biksu Cahaya>\n<NUSV Rarity: Epic>", "Lilitan kaki kain suci para penjaga ritual mata air abadi.", 55000, 173, extra_info="Boots; Set Biksu Cahaya (1/4)")
add_armor("Padusan Rosary Beads", 6, 1, "T4", 0, 10, None, "<INT: +6>\n<VIT: +6>\n<HRG Plus: +1%>\n<MRG Plus: +1%>\n<NUSV Set: Biksu Cahaya>\n<NUSV Rarity: Epic>", "Untaian biji suci pengalir berkah pemulihan raga tanpa henti.", 85000, 227, extra_info="Accessory; HP/MP Regen +1%; Set Biksu Cahaya (1/4)")
add_armor("Vessel of Padusan Sacred Water", 7, 1, "T4", 5, 5, [0,0,5,5,5,5,5,5], "<INT: +8>\n<VIT: +8>\n<NUSV Set: Biksu Cahaya>\n<NUSV Rarity: Epic>", "Kendi perak kecil pembawa air suci pembersih segala mara bahaya.", 110000, 230, extra_info="Relic; Healing Boost +25%; Set Biksu Cahaya (1/4)")

# Sayap Garuda (T4)
add_armor("Garuda Skyward Circlet", 3, 3, "T4", 8, 0, [0,0,0,8,0,0,3,0], "<AGI: +7>\n<DEX: +5>\n<Action Speed: +3>\n<Evasion: +5%>\n<NUSV Set: Sayap Garuda>\n<NUSV Rarity: Epic>", "Mahkota bulu elang emas penajam pandangan melintasi awan tebal.", 58000, 156, extra_info="Head Armor; Set Sayap Garuda (1/5)")
add_armor("Sayap Garuda Golden Feather Mail", 4, 3, "T4", 38, 0, None, "<AGI: +12>\n<DEX: +7>\n<Evasion: +10%>\n<Element Amplify Wind: +50%>\n<NUSV Set: Sayap Garuda>\n<NUSV Rarity: Epic>", "Baju zirah anyaman bulu emas prajurit langit pimpinan Jatayu.", 105000, 143, extra_info="Body Armor; Wind Amplify +50%; Set Sayap Garuda (1/5)")
add_armor("Garuda Skyclaw Greaves", 5, 3, "T4", 8, 0, [0,0,0,8,0,0,10,0], "<AGI: +8>\n<DEX: +4>\n<Action Speed: +5>\n<NUSV Set: Sayap Garuda>\n<NUSV Rarity: Epic>", "Pelindung cakar emas untuk mendarat dan meluncur cepat di udara.", 58000, 173, extra_info="Boots; Action Speed +5; Set Sayap Garuda (1/5)")
add_armor("Garuda Gale Buckler", 2, 5, "T4", 18, 0, None, "<AGI: +6>\n<VIT: +5>\n<Guard Efficiency: +25%>\n<Evasion: +8%>\n<NUSV Set: Sayap Garuda>\n<NUSV Rarity: Epic>", "Tameng bundar pembelok hujan panah dengan kibasan pusaran angin.", 72000, 131, extra_info="Shield; Set Sayap Garuda (1/5)")
add_armor("Sayap Garuda Golden Pin", 6, 1, "T4", 0, 0, [0,0,0,0,0,0,8,0], "<AGI: +8>\n<DEX: +5>\n<NUSV Set: Sayap Garuda>\n<NUSV Rarity: Epic>", "Sematan bulu sayap kencana lambang kehormatan tertinggi angkasa.", 88000, 228, extra_info="Accessory; Set Sayap Garuda (1/5)")

# Senopati Prabha (T5)
add_armor("Senopati Halo Helm", 3, 4, "T5", 18, 10, None, "<VIT: +8>\n<STR: +6>\n<NUSV Set: Senopati Prabha>\n<NUSV Rarity: Legendary>", "Helm fajar bermahkota halo cahaya suci penjaga kewibawaan komandan.", 260000, 154, extra_info="Head Armor; Set Senopati Prabha (1/5)")
add_armor("Senopati Dawnplate", 4, 4, "T5", 82, 26, [0,0,0,82,0,26,0,0], "<VIT: +16>\n<STR: +8>\n<Max SP: +60>\n<Physical Damage Reduction: +12%>\n<NUSV Set: Senopati Prabha>\n<NUSV Rarity: Legendary>", "Zirah pelat terkuat armada Prabha pelindung suci seluruh alam fana.", 490000, 139, extra_info="Body Armor; Physical Damage Reduction +12%; Set Senopati Prabha (1/5)")
add_armor("Senopati Dawn Greaves", 5, 4, "T5", 16, 8, [0,0,0,16,0,8,2,0], "<VIT: +6>\n<STR: +5>\n<Action Speed: +2>\n<NUSV Set: Senopati Prabha>\n<NUSV Rarity: Legendary>", "Sepatu zirah suci yang melangkah seringan sinar mentari pagi.", 260000, 174, extra_info="Boots; Set Senopati Prabha (1/5)")
add_armor("Senopati Dawnshield", 2, 6, "T5", 60, 24, None, "<VIT: +16>\n<STR: +6>\n<Max SP: +40>\n<Guard Efficiency: +75%>\n<NUSV Set: Senopati Prabha>\n<NUSV Rarity: Legendary>", "Perisai fajar pelindung agung penyerap gempuran kegelapan iblis.", 390000, 134, extra_info="Shield; Guard Efficiency +75%; Set Senopati Prabha (1/5)")
add_armor("Halo of Senopati Prabha", 6, 1, "T5", 6, 6, [0,0,6,6,6,6,6,6], "<VIT: +8>\n<STR: +8>\n<NUSV Set: Senopati Prabha>\n<NUSV Rarity: Legendary>", "Lingkaran suci anugerah sang panglima pengonversi luka raga jadi tenaga.", 350000, 226, extra_info="Accessory; Set Senopati Prabha (1/5)")

# Pawiyatan Prabha Suci (T5)
add_armor("Prabha Suci Archmage Circlet", 3, 2, "T5", 0, 20, [0,50,0,0,0,20,0,0], "<INT: +8>\n<LUK: +6>\n<NUSV Set: Prabha Suci>\n<NUSV Rarity: Legendary>", "Circlet emas putih penyimpan rahasia ilmu sihir cahaya tertinggi.", 250000, 159, extra_info="Head Armor; Set Prabha Suci (1/4)")
add_armor("Prabha Suci Archmage Robe", 4, 2, "T5", 32, 80, [0,120,0,32,0,80,0,0], "<INT: +16>\n<VIT: +8>\n<Max MP: +120>\n<Magic Damage Reduction: +18%>\n<NUSV Set: Prabha Suci>\n<NUSV Rarity: Legendary>", "Jubah keagungan pendeta agung penyalur berkah cahaya Sang Hyang.", 460000, 149, extra_info="Body Armor; Magic Damage Reduction +18%; Set Prabha Suci (1/4)")
add_armor("Prabha Suci Silk Sandals", 5, 2, "T5", 0, 16, [0,0,0,0,0,16,6,0], "<INT: +6>\n<AGI: +6>\n<MRG Plus: +2%>\n<NUSV Set: Prabha Suci>\n<NUSV Rarity: Legendary>", "Sandal sutra cahaya pemulih konsentrasi batin setiap kali berpijak.", 250000, 174, extra_info="Boots; MP Regen +2%; Set Prabha Suci (1/4)")
add_armor("Pendant of Jnanaprabha", 6, 1, "T5", 0, 15, [0,0,0,0,15,15,0,0], "<INT: +10>\n<LUK: +8>\n<NUSV Set: Prabha Suci>\n<NUSV Rarity: Legendary>", "Liontin kebijaksanaan penasihat sihir pelipatganda daya mantra suci.", 350000, 227, extra_info="Accessory; Set Prabha Suci (1/4)")

# Klan Naga Agnitra (T5 - Aksesoris & Relik)
add_armor("Adamantite Dragonscale Ring", 6, 1, "T5", 25, 0, None, "<VIT: +14>\n<STR: +8>\n<Physical Damage Reduction: +12%>\n<NUSV Set: Dragon Council>\n<NUSV Rarity: Legendary>", "Cincin sisik naga klan Adamantite pengeras raga bagai gunung batu.", 360000, 223, extra_info="Accessory; Physical DR +12%; Set Agnitra (1/6)")
add_armor("Mithril Dragonwing Charm", 6, 1, "T5", 0, 0, [0,0,0,0,0,0,10,0], "<AGI: +14>\n<DEX: +8>\n<Action Speed: +6>\n<Evasion: +8%>\n<NUSV Set: Dragon Council>\n<NUSV Rarity: Legendary>", "Jimat sayap naga klan Mithril penembus kecepatan batas angin.", 360000, 224, extra_info="Accessory; Action Speed +6; Set Agnitra (1/6)")
add_armor("Silver Wyrm Fang Pendant", 6, 1, "T5", 0, 0, [0,0,0,0,20,0,0,0], "<INT: +14>\n<LUK: +8>\n<Magic Penetration: +20%>\n<NUSV Set: Dragon Council>\n<NUSV Rarity: Legendary>", "Taring wyrm perak klan Silver peremuk dinding pertahanan mantra musuh.", 360000, 221, extra_info="Accessory; Magic Penetration +20%; Set Agnitra (1/6)")
add_armor("Orichalcum Dragonheart Signet", 6, 1, "T5", 0, 0, [250,0,20,0,0,0,0,0], "<STR: +15>\n<VIT: +12>\n<NUSV Set: Dragon Council>\n<NUSV Rarity: Legendary>", "Cincin stempel klan Orichalcum pemompa darah naga bersuhu lahar.", 360000, 220, extra_info="Accessory; Max HP +250; Set Agnitra (1/6)")
add_armor("Agnitra Molten Core", 7, 1, "T5", 0, 0, [0,0,15,0,15,0,0,0], "<STR: +10>\n<INT: +10>\n<NUSV Set: Dragon Council>\n<NUSV Rarity: Legendary>", "Inti magma kawah Mahasvara yang menyelimuti bilah dengan api purba.", 450000, 230, extra_info="Relic; Fire Infusion; Set Agnitra (1/6)")
add_armor("Fang of the Primal Wyrm", 7, 1, "T5", 0, 0, [0,0,25,0,0,0,0,0], "<STR: +12>\n<DEX: +8>\n<Armor Penetration: +25%>\n<NUSV Set: Dragon Council>\n<NUSV Rarity: Legendary>", "Taring naga tetua pertama yang merobek segala jenis zirah di dunia.", 450000, 230, extra_info="Relic; Armor Piercing +25%; Set Agnitra (1/6)")

# Kerajaan Drahkthar (T5)
add_armor("Drahkthar Dread Helm", 3, 4, "T5", 16, 0, [0,0,8,16,0,0,0,0], "<STR: +8>\n<LUK: +6>\n<NUSV Set: Drahkthar>\n<NUSV Rarity: Legendary>", "Helm bertanduk iblis penyebar teror keputusasaan di medan tempur.", 260000, 154, extra_info="Head Armor; Set Drahkthar (1/5)")
add_armor("Drahkthar Blood Carapace", 4, 4, "T5", 84, 0, [0,0,18,84,0,0,0,0], "<STR: +16>\n<VIT: +10>\n<Max SP: +50>\n<Physical Damage Reduction: +12%>\n<NUSV Set: Drahkthar>\n<NUSV Rarity: Legendary>", "Karapas berlumur darah paktum iblis peminum jiwa musuh yang terluka.", 480000, 139, extra_info="Body Armor; Set Drahkthar (1/5)")
add_armor("Drahkthar Spiked Greaves", 5, 4, "T5", 15, 0, [0,0,6,15,0,0,0,0], "<STR: +6>\n<AGI: +6>\n<NUSV Set: Drahkthar>\n<NUSV Rarity: Legendary>", "Sepatu besi berduri berkarat penyobek tubuh lawan di tanah.", 260000, 174, extra_info="Boots; Set Drahkthar (1/5)")
add_armor("Drahkthar Bone Bulwark", 2, 6, "T5", 58, 0, [0,0,10,58,0,0,0,0], "<VIT: +14>\n<STR: +8>\n<Guard Efficiency: +65%>\n<NUSV Set: Drahkthar>\n<NUSV Rarity: Legendary>", "Tameng tulang berhawa jahat pemantul seperempat luka fisik musuh.", 380000, 134, extra_info="Shield; Damage Reflection 25%; Set Drahkthar (1/5)")
add_armor("Seal of the 7 Sins", 6, 1, "T5", 0, 0, [0,0,15,0,15,0,0,0], "<STR: +8>\n<INT: +8>\n<LUK: +8>\n<NUSV Set: Drahkthar>\n<NUSV Rarity: Legendary>", "Meterai dosa Raksamala pemantik amukan kegelapan saat di ambang maut.", 360000, 225, extra_info="Accessory; Berserk on Low HP; Set Drahkthar (1/5)")

# Tatanan Ilusi Uru (T5)
add_armor("Uru Shroud Vestment", 4, 2, "T5", 28, 76, None, "<INT: +14>\n<AGI: +10>\n<LUK: +10>\n<Magic Evasion: +15%>\n<NUSV Set: Ilusi Uru>\n<NUSV Rarity: Legendary>", "Jubah kabut reruntuhan tenggelam pembuat wujud pemakai memudar.", 450000, 149, extra_info="Body Armor; Magic Evasion +15%; Set Ilusi Uru (1/3)")
add_armor("Uru Voidstriders", 5, 2, "T5", 0, 18, [0,0,0,0,0,18,4,0], "<AGI: +10>\n<INT: +8>\n<Action Speed: +4>\n<Evasion: +8%>\n<NUSV Set: Ilusi Uru>\n<NUSV Rarity: Legendary>", "Sepatu pengelana kehampaan yang berpijak tanpa menyentuh dimensi fana.", 250000, 174, extra_info="Boots; Action Speed +4; Set Ilusi Uru (1/3)")
add_armor("Eye of the Lost Uru", 7, 1, "T5", 8, 8, [0,0,8,8,8,8,8,8], "<INT: +12>\n<LUK: +12>\n<NUSV Set: Ilusi Uru>\n<NUSV Rarity: Legendary>", "Mata batu purba penyingkap seluruh rahasia kelemahan makhluk semesta.", 450000, 230, extra_info="Relic; True Sight (Pierce All Illusions); Set Ilusi Uru (1/3)")

# -------------------------------------------------------------
# APEX ARMORS, SHIELDS, & RELICS
# -------------------------------------------------------------
add_armor("Prabha Dawnplate", 4, 4, "APEX", 120, 45, [200,0,0,120,0,45,0,0], "<VIT: +24>\n<STR: +10>\n<Max HP: +200>\n<Max SP: +80>\n<Physical Damage Reduction: +18%>\n<HRG Plus: +3%>\n<NUSV Rarity: Mythic>", "Baju zirah agung fajar suci perlindungan tertinggi para ksatria dewa.", 0, 139, extra_info="Body Armor; HP Regen +3%; Phys DR +18%")
add_armor("Shadow Walker Garb", 4, 3, "APEX", 86, 0, [0,0,0,86,0,0,0,0], "<AGI: +18>\n<DEX: +10>\n<Critical Rate: +10%>\n<Evasion: +15%>\n<NUSV Rarity: Mythic>", "Zirah tenun bayangan malam pembuat pemakainya lenyap dari dunia fana.", 0, 144, extra_info="Body Armor; Evasion +15%; Crit +10%")
add_armor("Rootsilk Vestment", 4, 2, "APEX", 50, 110, [0,200,0,50,0,110,0,0], "<INT: +24>\n<VIT: +8>\n<Max MP: +200>\n<Magic Damage Reduction: +22%>\n<NUSV Rarity: Mythic>", "Jubah akar sutra primal Maharuha kebal terhadap segala kutukan semesta.", 0, 149, extra_info="Body Armor; Magic DR +22%; Debuff Immunity")
add_armor("Prabha Aegis Shield", 2, 6, "APEX", 84, 35, [0,0,0,84,0,35,0,0], "<VIT: +24>\n<STR: +10>\n<Max SP: +50>\n<Guard Efficiency: +100%>\n<NUSV Rarity: Mythic>", "Perisai fajar pelindung mutlak peniup mundur segala mara bahaya.", 0, 134, extra_info="Heavy Shield; Guard Efficiency +100%")
add_armor("Aegis of the Sky Sentinel", 2, 5, "APEX", 45, 0, [0,0,0,45,0,0,0,0], "<VIT: +14>\n<AGI: +12>\n<Guard Efficiency: +50%>\n<Evasion: +12%>\n<NUSV Rarity: Mythic>", "Tameng ringan sayap elang suci penghembus badai penolak serangan.", 0, 131, extra_info="Light Shield; Guard Efficiency +50%; Evasion +12%")

add_armor("Heart of the World Tree", 7, 1, "APEX", 12, 12, [0,0,12,12,12,12,12,12], "<VIT: +12>\n<INT: +12>\n<NUSV Rarity: Mythic>", "Jantung kehidupan Maharuha pemangkit seluruh sekutu dari kematian.", 0, 230, extra_info="Relic; Auto-Revive Sekutu Sekali per Tempur")
add_armor("Crown of Sang Hyang Cahaya", 7, 1, "APEX", 0, 35, [0,0,0,0,35,35,0,0], "<INT: +15>\n<LUK: +15>\n<NUSV Rarity: Mythic>", "Mahkota cahaya abadi pencipta berkah kesembuhan tanpa jeda waktu.", 0, 230, extra_info="Relic; Double Cast Healing Spells")
add_armor("Eye of Kala Laksana", 7, 1, "APEX", 0, 0, None, "<AGI: +15>\n<LUK: +15>\n<Critical Rate: +15%>\n<Evasion: +15%>\n<NUSV Rarity: Mythic>", "Mata sang waktu penembus takdir dan penyingkap celah maut lawan.", 0, 230, extra_info="Relic; Preemptive Strike 100%; Crit +15%")

print(f"Total Armors generated: {len(armors_data) - 1}")

# -------------------------------------------------------------
# SAVE DATABASE FILES
# -------------------------------------------------------------
# Clean output without _meta
clean_weapons = []
for w in weapons_data:
    if w is None:
        clean_weapons.append(None)
    else:
        cw = {k: v for k, v in w.items() if k != "_meta"}
        clean_weapons.append(cw)

with open(os.path.join(DATA_DIR, "Weapons.json"), "w", encoding="utf-8") as f:
    json.dump(clean_weapons, f, indent=2, ensure_ascii=False)
print("Saved Weapons.json")

clean_armors = []
for a in armors_data:
    if a is None:
        clean_armors.append(None)
    else:
        ca = {k: v for k, v in a.items() if k != "_meta"}
        clean_armors.append(ca)

with open(os.path.join(DATA_DIR, "Armors.json"), "w", encoding="utf-8") as f:
    json.dump(clean_armors, f, indent=2, ensure_ascii=False)
print("Saved Armors.json")

# Update starting equipment in Actors.json with legal, verified IDs
actors_file = os.path.join(DATA_DIR, "Actors.json")
if os.path.exists(actors_file):
    with open(actors_file, "r", encoding="utf-8") as f:
        actors = json.load(f)
        
    # Slot 0: Primary, Slot 1: Secondary, Slot 2: Helm, Slot 3: Armor, Slot 4: Boots, Slot 5: Acc, Slot 6: Relic
    # Actor 1 Cassian (Priest, Staff/Rune, Robe/Clothes):
    # Pine Staff (26), Linen Hood (36), Cotton Robe (11), Linen Shoes (51), Sapphire Ring (57)
    if len(actors) > 1 and actors[1]:
        actors[1]["equips"] = [26, 0, 36, 11, 51, 57, 0]
        
    # Actor 2 Hector (Paladin, Sword, Heavy Armor/Heavy Shield/Clothes):
    # Iron Sword (6), Iron Tower Shield (21), Iron Helm (26), Iron Plate (1), Iron Greaves (41), Ruby Ring (56)
    if len(actors) > 2 and actors[2]:
        actors[2]["equips"] = [6, 21, 26, 1, 41, 56, 0]
        
    # Actor 3 Jane (Rogue, Dagger, Light Armor/Clothes):
    # Iron Dagger (53), Leather Cap (31), Leather Vest (6), Leather Boots (46), Emerald Ring (58)
    if len(actors) > 3 and actors[3]:
        actors[3]["equips"] = [53, 0, 31, 6, 46, 58, 0]
        
    # Actor 4 Rama (Elementalist, Staff/Rune, Robe/Clothes):
    # Pine Staff (26), Linen Hood (36), Cotton Robe (11), Linen Shoes (51), Topaz Ring (59)
    if len(actors) > 4 and actors[4]:
        actors[4]["equips"] = [26, 0, 36, 11, 51, 59, 0]
        
    # Actor 5 FIGHTER (Fighter, Sword, Light Shield/Light Armor):
    # Iron Sword (6), Wooden Buckler (16), Leather Cap (31), Leather Vest (6), Leather Boots (46), Ruby Ring (56)
    if len(actors) > 5 and actors[5]:
        actors[5]["equips"] = [6, 16, 31, 6, 46, 56, 0]
        
    # Actor 6 APPRENTICE (Apprentice, Staff/Rune, Robe):
    # Pine Staff (26), Linen Hood (36), Cotton Robe (11), Linen Shoes (51), Sapphire Ring (57)
    if len(actors) > 6 and actors[6]:
        actors[6]["equips"] = [26, 0, 36, 11, 51, 57, 0]
        
    # Actor 7 SCOUT (Scout, 2H Bow, Light Armor):
    # Pine Longbow (43 - 2H so Secondary is 0), Leather Cap (31), Leather Vest (6), Leather Boots (46), Emerald Ring (58)
    if len(actors) > 7 and actors[7]:
        actors[7]["equips"] = [43, 0, 31, 6, 46, 58, 0]
        
    with open(actors_file, "w", encoding="utf-8") as f:
        json.dump(actors, f, indent=2, ensure_ascii=False)
    print("Updated starter equips in Actors.json successfully.")

# -------------------------------------------------------------
# GENERATE 01_Weapons.md
# -------------------------------------------------------------
print("Generating 01_Weapons.md documentation...")

def format_notes(note):
    tags = [line.strip() for line in note.split("\n") if line.strip() and not line.startswith("<NUSV Hand Slot") and not line.startswith("<NUSV Rarity")]
    return ", ".join(f"`{t}`" for t in tags) if tags else "-"

md_w = []
md_w.append("---")
md_w.append("title: Weapons_Database")
md_w.append("tags:")
md_w.append("  - Sistem_Game_Ekonomi")
md_w.append("  - Equipment")
md_w.append("  - Weapon_Database")
md_w.append("  - Turn_Based_RPG")
md_w.append("---\n")
md_w.append("# ⚔️ Database Perlengkapan: Weapons (Senjata Petualang)\n")
md_w.append(f"Dokumen ini memuat seluruh **{len(weapons_data) - 1} Senjata Resmi** di dunia Nusvanir yang telah terkalibrasi ke dalam sistem **Turn-Based RPG**, mengacu pada [nusvanir-combat-stats/SKILL.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/.agents/skills/nusvanir-combat-stats/SKILL.md).\n")
md_w.append("> [!NOTE]")
md_w.append("> **Struktur Senjata Nusvanir:**")
md_w.append("> - **10 Tipe Senjata Resmi:** Long Sword (2H), Sword (1H), Gloves (1H), Spear (1H), Axe (1H), Staff (1H), Rune (1H), Long Bow (2H), Crossbow (1H), Dagger (1H).")
md_w.append("> - **Sistem Hand Slot:** `1H Primary` dapat dipadukan dengan tameng/offhand di slot Secondary; `2H Primary` otomatis menyegel slot secondary.")
md_w.append("> - **6 Tingkat Rarity:** ⚪ Common (Tier 1), 🟢 Uncommon (Tier 2), 🔵 Rare (Tier 3), 🟣 Epic (Tier 4), 🟡 Legendary (Tier 5), 🔴 Mythic (Tier Apex).\n")
md_w.append("---\n")
md_w.append("# BAGIAN I: SENJATA DASAR (BASE WEAPONS — TIER 1 S/D TIER 5)\n")

# Group base weapons by wtypeId (1..10, first 57 weapons)
base_weapons = [w for w in weapons_data if w and w["_meta"]["tier"] != "APEX" and "<NUSV Set:" not in w["note"]]

for wt in range(1, 11):
    w_list = [w for w in base_weapons if w["wtypeId"] == wt]
    wt_name = wtype_names[wt]
    md_w.append(f"## 🗡️ Tipe {wt:02d}. {wt_name}\n")
    md_w.append("| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |")
    md_w.append("| :---: | :---: | :---| :---: | :---| :---| :---|")
    for w in w_list:
        stat_str = f"ATK +{w['_meta']['atk']}" if w['_meta']['atk'] > 0 else f"MAT +{w['_meta']['mat']}"
        md_w.append(f"| **{w['_meta']['tier']}** | **{w['id']:02d}** | **{w['name']}** | `{stat_str}` | {format_notes(w['note'])} | {w['_meta']['extra_info']} | {w['description']} |")
    md_w.append("\n")

md_w.append("---\n")
md_w.append("# BAGIAN II: SENJATA KHUSUS FAKSI & WILAYAH (REGIONAL & FACTION SETS)\n")
md_w.append("| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |")
md_w.append("| :---: | :---: | :---| :---: | :---| :---| :---|")
faction_weapons = [w for w in weapons_data if w and "<NUSV Set:" in w["note"]]
for w in faction_weapons:
    stat_str = f"ATK +{w['_meta']['atk']}" if w['_meta']['atk'] > 0 else f"MAT +{w['_meta']['mat']}"
    md_w.append(f"| **{w['_meta']['tier']}** | **{w['id']:02d}** | **{w['name']}** | `{stat_str}` | {format_notes(w['note'])} | {w['_meta']['extra_info']} | {w['description']} |")
md_w.append("\n")

md_w.append("---\n")
md_w.append("# BAGIAN III: SENJATA PUNCAK (DEDICATED TIER APEX / MYTHIC WEAPONS)\n")
md_w.append("| Tier | ID | Nama Senjata Apex | Stat Utama | Base Stat Notetags | Efek Puncak & Keunikan | Deskripsi In-Game |")
md_w.append("| :---: | :---: | :---| :---: | :---| :---| :---|")
apex_weapons = [w for w in weapons_data if w and w["_meta"]["tier"] == "APEX"]
for w in apex_weapons:
    stat_str = f"ATK +{w['_meta']['atk']}" if w['_meta']['atk'] > 0 else f"MAT +{w['_meta']['mat']}"
    md_w.append(f"| **APEX** | **{w['id']:02d}** | **{w['name']}** | `{stat_str}` | {format_notes(w['note'])} | {w['_meta']['extra_info']} | {w['description']} |")
md_w.append("\n")

with open(os.path.join(DOCS_DIR, "01_Weapons.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(md_w))
print("Saved 01_Weapons.md")

# -------------------------------------------------------------
# GENERATE 02_Armors.md
# -------------------------------------------------------------
print("Generating 02_Armors.md documentation...")

md_a = []
md_a.append("---")
md_a.append("title: Armors_Database")
md_a.append("tags:")
md_a.append("  - Sistem_Game_Ekonomi")
md_a.append("  - Equipment")
md_a.append("  - Armor_Database")
md_a.append("  - Turn_Based_RPG")
md_a.append("---\n")
md_a.append("# 🛡️ Database Perlengkapan: Armors & Protective Gear (Zirah, Tameng, Aksesori, & Relik)\n")
md_a.append(f"Dokumen ini memuat seluruh **{len(armors_data) - 1} Zirah & Pelindung Resmi** di dunia Nusvanir yang telah terkalibrasi ke dalam sistem **Turn-Based RPG**, mengacu pada [nusvanir-combat-stats/SKILL.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/.agents/skills/nusvanir-combat-stats/SKILL.md).\n")
md_a.append("> [!NOTE]")
md_a.append("> **Struktur Pelindung Nusvanir:**")
md_a.append("> - **Slot Perlengkapan (etypeId):** Secondary Weapon (Tameng/Offhand), Helm, Armor (Body), Boots, Accessory, Relic.")
md_a.append("> - **Kategori Armor:** Heavy Armor, Light Armor, Magic Robe, Heavy Shield, Light Shield, Accessories, & Relics.")
md_a.append("> - **Sistem Set Bonus Regional:** Memasang set zirah faksi membuka sinergi pasif kuat yang selaras dengan kultur dan biologi ras bersangkutan.")
md_a.append("> - **Slot Aksesori & Relik Universal:** Seluruh kelas dapat mengenakan Aksesori dan Relik tanpa batasan kelas zirah.\n")
md_a.append("---\n")
md_a.append("# BAGIAN I: PERLENGKAPAN PELINDUNG DASAR (BASE ARMORS — TIER 1 S/D TIER 5)\n")

base_armors = [a for a in armors_data if a and a["_meta"]["tier"] != "APEX" and "<NUSV Set:" not in a["note"]]

# Group by category
armor_cats = [
    ("Heavy Armor (Pelindung Badan Berat)", [a for a in base_armors if a["etypeId"] == 4 and a["atypeId"] == 4]),
    ("Light Armor (Pelindung Badan Ringan)", [a for a in base_armors if a["etypeId"] == 4 and a["atypeId"] == 3]),
    ("Magic Robe (Jubah Tenun Sihir)", [a for a in base_armors if a["etypeId"] == 4 and a["atypeId"] == 2]),
    ("Light Shield (Tameng Ringan & Buckler)", [a for a in base_armors if a["etypeId"] == 2 and a["atypeId"] == 5]),
    ("Heavy Shield (Tameng Menara & Bulwark)", [a for a in base_armors if a["etypeId"] == 2 and a["atypeId"] == 6]),
    ("Heavy Helm (Helm Besi & Pelindung Kepala Berat)", [a for a in base_armors if a["etypeId"] == 3 and a["atypeId"] == 4]),
    ("Light Cap (Topi Kulit & Tudung Gesit)", [a for a in base_armors if a["etypeId"] == 3 and a["atypeId"] == 3]),
    ("Magic Hood (Tudung Magis & Mahkota Sihir)", [a for a in base_armors if a["etypeId"] == 3 and a["atypeId"] == 2]),
    ("Heavy Greaves (Pelindung Kaki Pelat Besi)", [a for a in base_armors if a["etypeId"] == 5 and a["atypeId"] == 4]),
    ("Light Boots (Sepatu Bot Kulit Berkelincahan)", [a for a in base_armors if a["etypeId"] == 5 and a["atypeId"] == 3]),
    ("Magic Shoes (Sandal & Selop Kain Bertapa)", [a for a in base_armors if a["etypeId"] == 5 and a["atypeId"] == 2]),
    ("Accessories (Cincin Permata & Jimat Tempur Dasar)", [a for a in base_armors if a["etypeId"] == 6])
]

for title, cat_items in armor_cats:
    md_a.append(f"## 🛡️ {title}\n")
    md_a.append("| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |")
    md_a.append("| :---: | :---: | :---| :---: | :---| :---| :---|")
    for a in cat_items:
        def_val = a["_meta"]["def_val"]
        mdf_val = a["_meta"]["mdf_val"]
        stat_parts = []
        if def_val > 0: stat_parts.append(f"DEF +{def_val}")
        if mdf_val > 0: stat_parts.append(f"MDF +{mdf_val}")
        stat_str = ", ".join(stat_parts) if stat_parts else "Stat Spesial"
        md_a.append(f"| **{a['_meta']['tier']}** | **{a['id']:02d}** | **{a['name']}** | `{stat_str}` | {format_notes(a['note'])} | {a['_meta']['extra_info']} | {a['description']} |")
    md_a.append("\n")

md_a.append("---\n")
md_a.append("# BAGIAN II: PERLENGKAPAN KHUSUS FAKSI & WILAYAH (REGIONAL & FACTION SETS)\n")
md_a.append("| Tier | ID | Nama Perlengkapan | Kategori Slot | Stat Utama | Base Stat Notetags | Efek & Sinergi | Deskripsi In-Game |")
md_a.append("| :---: | :---: | :---| :---: | :---: | :---| :---| :---|")
faction_armors = [a for a in armors_data if a and "<NUSV Set:" in a["note"]]
for a in faction_armors:
    def_val = a["_meta"]["def_val"]
    mdf_val = a["_meta"]["mdf_val"]
    stat_parts = []
    if def_val > 0: stat_parts.append(f"DEF +{def_val}")
    if mdf_val > 0: stat_parts.append(f"MDF +{mdf_val}")
    stat_str = ", ".join(stat_parts) if stat_parts else "Stat Spesial"
    slot_name = etype_names.get(a["etypeId"], "Armor")
    md_a.append(f"| **{a['_meta']['tier']}** | **{a['id']:02d}** | **{a['name']}** | `{slot_name}` | `{stat_str}` | {format_notes(a['note'])} | {a['_meta']['extra_info']} | {a['description']} |")
md_a.append("\n")

md_a.append("---\n")
md_a.append("# BAGIAN III: PERLENGKAPAN PELINDUNG PUNCAK (DEDICATED TIER APEX / MYTHIC TABLES)\n")
md_a.append("| Tier | ID | Nama Perlengkapan Apex | Kategori Slot | Stat Utama | Base Stat Notetags | Efek Puncak & Mitigasi | Deskripsi In-Game |")
md_a.append("| :---: | :---: | :---| :---: | :---: | :---| :---| :---|")
apex_armors = [a for a in armors_data if a and a["_meta"]["tier"] == "APEX"]
for a in apex_armors:
    def_val = a["_meta"]["def_val"]
    mdf_val = a["_meta"]["mdf_val"]
    stat_parts = []
    if def_val > 0: stat_parts.append(f"DEF +{def_val}")
    if mdf_val > 0: stat_parts.append(f"MDF +{mdf_val}")
    stat_str = ", ".join(stat_parts) if stat_parts else "Stat Spesial"
    slot_name = etype_names.get(a["etypeId"], "Armor")
    md_a.append(f"| **APEX** | **{a['id']:02d}** | **{a['name']}** | `{slot_name}` | `{stat_str}` | {format_notes(a['note'])} | {a['_meta']['extra_info']} | {a['description']} |")
md_a.append("\n")

with open(os.path.join(DOCS_DIR, "02_Armors.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(md_a))
print("Saved 02_Armors.md")

print("\n=== REBUILD PROCESS COMPLETED SUCCESSFULLY! ===")
