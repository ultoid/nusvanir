#!/usr/bin/env python3
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

DATA_DIR = 'Game Project/Tales of The Dark Time/data'
STATES_FILE = os.path.join(DATA_DIR, 'States.json')
RACES_FILE = os.path.join(DATA_DIR, 'Races.json')
CLASSES_FILE = os.path.join(DATA_DIR, 'Classes.json')
OUTPUT_FILE = '06_Sistem Game & Ekonomi/Kamus_State_&_Status_Efek.md'

with open(STATES_FILE, 'r', encoding='utf-8') as f:
    states = json.load(f)

races_data = []
if os.path.exists(RACES_FILE):
    with open(RACES_FILE, 'r', encoding='utf-8') as f:
        races_data = json.load(f)

classes_data = []
if os.path.exists(CLASSES_FILE):
    with open(CLASSES_FILE, 'r', encoding='utf-8') as f:
        classes_data = json.load(f)

md = []
md.append("---")
md.append("title: Kamus_State_&_Status_Efek")
md.append("tags:")
md.append("  - Sistem_Game_Ekonomi")
md.append("  - Combat_Engine")
md.append("  - States_Database")
md.append("  - Status_Effects")
md.append("  - Turn_Based_RPG")
md.append("---\n")
md.append("# 📜 Kamus Status Efek & State Tempur Nusvanir\n")
md.append("> **Arsitektur State Sederhana, Intuitif, dan Terstruktur (Model Turn-Based JRPG / Pokémon-Style)**\n")
md.append("Dokumen ini adalah **kodifikasi resmi seluruh State, Status Efek, Buff/Debuff Stat Stages, Stance Tempur, serta Pasif Ras & Kelas** dalam game RPG *Tales of The Dark Time* (Nusvanir).")
md.append("Seluruh state telah disederhanakan dan dipadatkan menjadi **109 State Terstruktur** agar mudah dipahami oleh pemain, tanpa *bloatware* atau state redundant yang membebani memori.")
md.append("\n---\n")

# SECTION 1
md.append("## 🧭 1. Arsitektur & Filosofi Desain State Tempur\n")
md.append("### A. Eliminasi State Bloat & Adopsi Sistem Universal")
md.append("Sebelum pembaruan ini, database memiliki lebih dari 275 entri state yang tumpang tindih dan membingungkan. Sistem kini dirampingkan mengikuti prinsip **konsistensi universal ala Pokémon / classic JRPG**:")
md.append("1. **Status Ailments Pokok (ID 1–20):** Kondisi abnormal klasik (Death, Defend, Poison, Burn, Bleed, Paralyze, Sleep, Confuse, Curse, Stun, Slow, Freeze, Blind, Fear, Silence, Root, Vulnerable, Haste, Taunt).")
md.append("2. **Penanda Taktikal & Reaksi Elemen (ID 21–25):** Efek status elemental situasional (Soaked, Shock, Petrify, Float, Marked).")
md.append("3. **Pengubah Stat Universal / Stat Stages (ID 26–37):** Seluruh skill buff dan debuff dari 50 kelas menerapkan pengubah stat seragam (*ATK Up/Down, DEF Up/Down, MAT Up/Down, MDF Up/Down, Speed Up, Crit Focus, Evasion Up, Barrier*). Pemain langsung memahami efeknya secara instan tanpa perlu membaca puluhan nama state berbeda.")
md.append("4. **Mode Tempur & Stance Spesifik (ID 38–44):** Stance unik untuk kelas spesifik (*Berserk Mode, Dragon Stance, Shadow Mode, Avatar of Guardian, State of Nirvana, Chi Hyper-Burst, Ancestral Protection*).")
md.append("5. **Pasif Universal (ID 45–47):** State pasif untuk trait aksesoris (*Iron Skin, Mind Focus, Fleet Footed*).")
md.append("6. **Pasif Alami Ras (ID 48–59):** 12 sifat bawaan ras karakter aktif permanen via `NUSV_RaceSystem`.")
md.append("7. **Pasif Alami Kelas (ID 60–109):** 50 pasif kelas bawaan terhubung langsung via notetag `<Passive State: ID>` di `Classes.json`.\n")

# Helper function
def format_traits(traits):
    if not traits:
        return "None"
    parts = []
    param_names = ["MHP", "MMP", "ATK", "DEF", "MAT", "MDF", "AGI", "LUK"]
    xparam_names = ["HIT", "EVA", "CRI", "CEV", "MEV", "MRF", "CNT", "HRG", "MRG", "TRG"]
    sparam_names = ["TGR", "GRD", "REC", "PHA", "MCR", "TCR", "PDR", "MDR", "FDR", "EXR"]
    elem_names = ["", "Physical", "Fire", "Ice", "Thunder", "Water", "Earth", "Wind", "Light", "Dark"]

    for tr in traits:
        c = tr.get("code")
        d = tr.get("dataId")
        v = tr.get("value", 0)
        if c == 11 and d < len(elem_names):
            parts.append(f"Elemen {elem_names[d]} ×{int(v*100)}%")
        elif c == 21 and d < len(param_names):
            diff = int(round((v - 1.0) * 100))
            sign = "+" if diff > 0 else ""
            parts.append(f"{param_names[d]} {sign}{diff}%")
        elif c == 22 and d < len(xparam_names):
            diff = int(round(v * 100))
            sign = "+" if diff > 0 else ""
            parts.append(f"{xparam_names[d]} {sign}{diff}%")
        elif c == 23 and d < len(sparam_names):
            if d == 0:
                parts.append(f"Target Rate (Agro) ×{int(v*100)}%")
            elif d in [6, 7]:
                parts.append(f"Damage Diterima ×{int(v*100)}%")
            else:
                parts.append(f"{sparam_names[d]} ×{int(v*100)}%")
        elif c == 32:
            parts.append(f"Kebal State #{d}")
        elif c == 42:
            parts.append(f"Segel Skill Type #{d}")
        elif c == 62:
            parts.append("Karakteristik Bertahan (Guard)")
    return "; ".join(parts) if parts else "Khusus"

# SECTION 2: CANONICAL STATUS AILMENTS
md.append("---\n")
md.append("## ☣️ 2. Status Ailments Kanonikal (ID 1 – 20)\n")
md.append("| ID | Nama State | Ikon | Prioritas | Pembatasan (*Restriction*) | Durasi | Lepas Kena Hit | Pengaruh Mekanis Formula & Pipeline |")
md.append("|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---|")

for sid in range(1, 21):
    s = states[sid]
    if not s or not s.get("name"): continue
    name = s.get("name")
    icon = s.get("iconIndex", 0)
    prio = s.get("priority", 50)
    restr_val = s.get("restriction", 0)
    restr = "Bebas" if restr_val == 0 else ("Serang Acak" if restr_val in [1, 2] else "Lumpuh Total")
    t_min = s.get("minTurns", 1)
    t_max = s.get("maxTurns", 1)
    t_str = f"{t_min} T" if t_min == t_max else f"{t_min}–{t_max} T"
    by_dmg = "Ya (100%)" if s.get("removeByDamage") and s.get("chanceByDamage", 0) == 100 else ("Ya (50%)" if s.get("removeByDamage") else "Tidak")
    traits_desc = format_traits(s.get("traits", []))
    md.append(f"| **#{sid}** | **{name}** | `{icon}` | `{prio}` | `{restr}` | `{t_str}` | `{by_dmg}` | {traits_desc} |")

md.append("\n### Rincian Efek Status Ailments")
for sid in range(1, 21):
    s = states[sid]
    if not s or not s.get("name"): continue
    name = s.get("name")
    note = s.get("note", "").strip()
    md.append(f"#### 🔹 [#{sid}] {name}")
    md.append(f"- **Ikon & Prioritas Tampilan:** `Icon #{s.get('iconIndex')}` | Prioritas: `{s.get('priority')}`")
    md.append(f"- **Durasi:** `{s.get('minTurns')}–{s.get('maxTurns')} Giliran` (Turn End)")
    md.append(f"- **Mekanik:** {format_traits(s.get('traits', []))}")
    if note:
        md.append(f"- **Deskripsi Resmi:** *{note.replace(chr(10), ' ')}*")
    md.append("")

# SECTION 3: TACTICAL MARKERS
md.append("---\n")
md.append("## ⚡ 3. Penanda Taktikal & Kondisi Elemen (ID 21 – 25)\n")
md.append("| ID | Nama State | Ikon | Prioritas | Pembatasan | Durasi | Efek Sinergi Taktikal & Mekanik |")
md.append("|:---:|:---|:---:|:---:|:---:|:---|")

for sid in range(21, 26):
    s = states[sid]
    if not s or not s.get("name"): continue
    name = s.get("name")
    icon = s.get("iconIndex", 0)
    prio = s.get("priority", 50)
    restr_val = s.get("restriction", 0)
    restr = "Bebas" if restr_val == 0 else "Lumpuh Total"
    t_str = f"{s.get('minTurns')} T"
    traits_desc = format_traits(s.get("traits", []))
    md.append(f"| **#{sid}** | **{name}** | `{icon}` | `{prio}` | `{restr}` | `{t_str}` | {traits_desc} |")

md.append("\n### Rincian Sinergi Taktikal")
for sid in range(21, 26):
    s = states[sid]
    if not s or not s.get("name"): continue
    md.append(f"#### 🔸 [#{sid}] {s.get('name')}")
    md.append(f"- **Deskripsi:** *{s.get('note','').strip()}*")
    md.append("")

# SECTION 4: UNIVERSAL STAT STAGES (ID 26 - 37)
md.append("---\n")
md.append("## 📊 4. Pengubah Stat Universal / Stat Stages (ID 26 – 37)\n")
md.append("Sistem ini bekerja seperti kenaikan/penurunan *Stage* pada Pokémon. Seluruh jurus penguat dan pelemah dari 50 kelas menerapkan salah satu dari ID berikut:\n")
md.append("| ID | Nama Modifikasi Stat | Ikon | Durasi | Nilai Modifikasi (*Stage*) | Keterangan & Skill Pengguna Contoh |")
md.append("|:---:|:---|:---:|:---:|:---:|:---|")

stage_info = {
    26: ("ATK Up", "Serangan Fisik (ATK) +25%", "Battle Cry (Fighter), War Howl (Warrior), King's Dominion (Champion)"),
    27: ("ATK Down", "Serangan Fisik (ATK) -25%", "Dread Provocation (Death Knight), Suppressing Strike"),
    28: ("DEF Up", "Pertahanan Fisik (DEF) +30%", "War Howl, Granite Wall, Frost Armor, Knight's Challenge"),
    29: ("DEF Down", "Pertahanan Fisik (DEF) -30%", "Sunder Armor, Bone Crusher, Colossus Shatter"),
    30: ("MAT Up", "Serangan Sihir (MAT) +25%", "Inner Focus, Arcane Charge"),
    31: ("MAT Down", "Serangan Sihir (MAT) -25%", "Magic Dampener, Mana Disrupt"),
    32: ("MDF Up", "Pertahanan Sihir (MDF) +30%", "Granite Wall (Geomancer), Sacred Ward (Cleric)"),
    33: ("MDF Down", "Pertahanan Sihir (MDF) -30%", "Spirit Cleave, Hex of Frailty"),
    34: ("Speed Up", "Kecepatan Aksi (AGI) +35%", "Tailwind Aura (Windrunner), Grand Haste (Chronon), Gale Step"),
    35: ("Critical Focus", "Peluang Kritikal (CRI) +30%", "Eagle Eye (Archer), Hawkeye Precision, Focus Energy"),
    36: ("Evasion Up", "Peluang Elakan (EVA) +25%", "Tailwind Aura, Magnetic Repulsion, Shadow Clone Trick"),
    37: ("Barrier", "Damage Diterima (PDR & MDR) -30%", "Dragon Scale Guard, Aether Barrier, Intercept")
}

for sid in range(26, 38):
    s = states[sid]
    if not s or not s.get("name"): continue
    name, val, ex = stage_info.get(sid, (s.get("name"), format_traits(s.get("traits", [])), "-"))
    md.append(f"| **#{sid}** | **{name}** | `{s.get('iconIndex')}` | `3 Turn` | **{val}** | {ex} |")

# SECTION 5: SPECIAL BATTLE STANCES (ID 38 - 44)
md.append("\n---\n")
md.append("## 🥋 5. Mode Tempur & Kuda-kuda Khusus (ID 38 – 44)\n")
md.append("| ID | Nama Mode Tempur | Ikon | Durasi | Kelas Terkait | Efek & Mekanik Khusus |")
md.append("|:---:|:---|:---:|:---:|:---:|:---|")

stance_info = {
    38: ("Berserk Mode", "Berserker (#30 Berserker Frenzy)", "ATK +50%, DEF -25%, menguras 5% HP per turn"),
    39: ("Dragon Stance", "Dragoon (#72 Dragon Stance)", "ATK +25%, AGI +20%, Counter Rate +30%"),
    40: ("Shadow Mode", "Thief / Shadow Walker (#221 Shadow Meld)", "Tidak dapat ditarget (TGR 5%), Evasion +60%, Serangan berikutnya pasti Critical"),
    41: ("Avatar of Guardian", "Paladin / Guardian (#347 Avatar of Guardian)", "Mengunci target (Taunt 1000%), DEF +50%, MDF +50%, Efisiensi Bertahan +50%"),
    42: ("State of Nirvana", "Monk / Asura (#81 State of Nirvana)", "Kebal total 100% terhadap seluruh debuff & ailments, SP Regen +10%, MDF +30%"),
    43: ("Chi Hyper-Burst", "Qi Master (#76 Chi Hyper-Burst)", "Imun penurunan debuff stat, ATK & MAT +25%, SP Regen +8%"),
    44: ("Ancestral Protection", "Shaman (#163 Ancestral Spirit Ward)", "Mengurangi damage 20% dan menolak 1 serangan fatal (Endure 1 HP)")
}

for sid in range(38, 45):
    s = states[sid]
    if not s or not s.get("name"): continue
    name, cls, ef = stance_info.get(sid, (s.get("name"), "-", format_traits(s.get("traits", []))))
    md.append(f"| **#{sid}** | **{name}** | `{s.get('iconIndex')}` | `{s.get('minTurns')} Turn` | **{cls}** | {ef} |")

# SECTION 6: UNIVERSAL PASSIVES (ID 45 - 47)
md.append("\n---\n")
md.append("## 🛡️ 6. Pasif Universal Peralatan (ID 45 – 47)\n")
md.append("| ID | Nama Pasif | Ikon | Tipe | Efek Modifikasi Permanen |")
md.append("|:---:|:---|:---:|:---:|:---|")
md.append("| **#45** | **Pasif: Iron Skin** | `81` | Auto-Passive | Meningkatkan Pertahanan Fisik (**DEF +10%**) permanen |")
md.append("| **#46** | **Pasif: Mind Focus** | `64` | Auto-Passive | Meningkatkan Serangan Sihir (**MAT +10%**) dan Max MP +10% permanen |")
md.append("| **#47** | **Pasif: Fleet Footed** | `82` | Auto-Passive | Meningkatkan Kecepatan (**AGI +15%**) dan Elakan (**EVA +5%**) permanen |")

# SECTION 7: 12 RACE PASSIVES (ID 48 - 59)
md.append("\n---\n")
md.append("## 🧬 7. 12 Pasif Alami Ras Karakter (ID 48 – 59)\n")
md.append("Pasif alami ras terpasang otomatis ke aktor berdasarkan penentuan ras bawaan di `NUSV_RaceSystem`:\n")
md.append("| State ID | Nama Ras | Nama Internasional | Ikon | Modifikator Atribut Dasar (6 Base Stats) | Lore & Karakteristik |")
md.append("|:---:|:---|:---:|:---:|:---|:---|")

race_map = {}
for r in races_data:
    if r and r.get("stateId"):
        race_map[r["stateId"]] = r

for sid in range(48, 60):
    s = states[sid]
    if not s or not s.get("name"): continue
    r = race_map.get(sid, {})
    r_name = s.get("name")
    eng_name = r.get("englishName", "-")
    mods = r.get("modifiers", {})
    mod_str = f"STR ×{mods.get('str', 1.0)}, INT ×{mods.get('int', 1.0)}, DEX ×{mods.get('dex', 1.0)}, AGI ×{mods.get('agi', 1.0)}, VIT ×{mods.get('vit', 1.0)}, LUK ×{mods.get('luk', 1.0)}" if mods else format_traits(s.get("traits", []))
    desc = r.get("description", "-")
    md.append(f"| **#{sid}** | **{r_name}** | *{eng_name}* | `{s.get('iconIndex')}` | {mod_str} | {desc} |")

# SECTION 8: 50 CLASS PASSIVES (ID 60 - 109)
md.append("\n---\n")
md.append("## ⚔️ 8. 50 Pasif Alami Kelas (ID 60 – 109)\n")
md.append("Setiap kelas memiliki 1 pasif alami eksklusif yang disematkan langsung via notetag `<Passive State: ID>` di `Classes.json`:\n")
md.append("| State ID | Nama Pasif Kelas | Ikon | Target Kelas & Tier | Efek Modifikasi Parameter & Traits |")
md.append("|:---:|:---|:---:|:---|:---|")

for sid in range(60, 110):
    s = states[sid]
    if not s or not s.get("name"): continue
    cid = sid - 59
    cls = classes_data[cid] if cid < len(classes_data) and classes_data[cid] else {}
    cname = cls.get("name", f"Class #{cid}")
    traits_desc = format_traits(s.get("traits", []))
    note = s.get("note", "").replace(chr(10), " ")
    md.append(f"| **#{sid}** | **{s.get('name')}** | `{s.get('iconIndex')}` | **{cname}** | {traits_desc} |")

with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    f.write("\n".join(md))

print(f"Successfully generated clean codex at {OUTPUT_FILE} ({len(md)} lines)")
