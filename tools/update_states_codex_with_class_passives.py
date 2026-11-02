#!/usr/bin/env python3
"""
tools/update_states_codex_with_class_passives.py
Appends Section 4 (Innate Class Passive States: ID 226 - 275) to 06_Sistem Game & Ekonomi/Kamus_State_&_Status_Efek.md
"""

import sys
from pathlib import Path
from apply_class_ability_states import CLASS_ABILITIES_CONFIG

CODEX_PATH = Path("06_Sistem Game & Ekonomi/Kamus_State_&_Status_Efek.md")

with open(CODEX_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# Check if section 4 already exists
if "## 👑 4. Innate Class Passive States (ID 226 – 275)" in content:
    content = content.split("## 👑 4. Innate Class Passive States (ID 226 – 275)")[0].strip()

sec4 = []
sec4.append("\n\n---\n")
sec4.append("## 👑 4. Innate Class Passive States (ID 226 – 275)\n")
sec4.append("Status pasif bawaan kelas (*Class Abilities*) yang otomatis aktif saat karakter berganti kelas via plugin `YEP_AutoPassiveStates` (`<Passive State: ID>`). Seluruh bonus stat disinkronkan langsung ke kalkulasi `NUSV_StatSystem`.\n")

sec4.append("| ID | Nama Pasif Kelas | Kelas Pemilik | Ikon | Modifikator Stat Utama | Catatan Desain & Efek Tempur |")
sec4.append("|:---:|:---|:---:|:---:|:---|:---|")

for class_id, cfg in CLASS_ABILITIES_CONFIG.items():
    state_id = 225 + class_id
    name = cfg["name"]
    cls_name = cfg["class_name"]
    icon = cfg["icon"]
    notes = cfg["notes"].replace("\n", " <br> ")
    desc_clean = cfg["notes"].split("Keahlian pasif bawaan")[1].strip() if "Keahlian pasif bawaan" in cfg["notes"] else ""
    if ":" in desc_clean:
        desc_clean = desc_clean.split(":", 1)[1].strip()

    # Stat summary
    stat_summary = []
    for line in cfg["notes"].splitlines():
        if line.startswith("<") and not any(tag in line for tag in ["<Passive", "[IMPLEMENTATION", "[PLUGIN"]):
            stat_summary.append(f"`{line}`")
    stat_str = ", ".join(stat_summary) if stat_summary else "-"

    sec4.append(f"| **{state_id}** | **Pasif: {name}** | `{cls_name}` | `{icon}` | {stat_str} | {desc_clean} |")

sec4.append("\n### Rincian Lengkap 50 Pasif Bawaan Kelas (Class Abilities)\n")

for class_id, cfg in CLASS_ABILITIES_CONFIG.items():
    state_id = 225 + class_id
    name = cfg["name"]
    cls_name = cfg["class_name"]
    icon = cfg["icon"]
    desc_clean = cfg["notes"].split("Keahlian pasif bawaan")[1].strip() if "Keahlian pasif bawaan" in cfg["notes"] else ""
    if ":" in desc_clean:
        desc_clean = desc_clean.split(":", 1)[1].strip()

    sec4.append(f"#### 🛡️ [{state_id}] Pasif: {name}")
    sec4.append(f"- **Kelas Asal:** `{cls_name}` (Class ID: `{class_id}`) | Ikon Indeks: `{icon}`")
    sec4.append(f"- **Kategori & Durasi:** `Passive State` | `Permanen (Auto-Passive)` | Prioritas Tampilan: `50`")
    sec4.append(f"- **Deskripsi Kemampuan:** *\"{desc_clean}\"*")
    sec4.append("- **Notetag Engine:**")
    sec4.append("```text")
    sec4.append(cfg["notes"])
    sec4.append("```\n")

final_content = content + "".join(sec4)

with open(CODEX_PATH, "w", encoding="utf-8") as f:
    f.write(final_content)

print(f"Successfully appended Section 4 to {CODEX_PATH}!")

