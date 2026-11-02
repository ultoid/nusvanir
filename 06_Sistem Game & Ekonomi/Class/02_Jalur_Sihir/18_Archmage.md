---
title: Archmage
class_id: 34
tier: 5
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 60
primary_role: Grand Elemental Archmage & Meteor Cataclysm
tags:
  - Class_Database
  - Tier_5
  - Sihir
---

# 🛡️ Database Kelas: Archmage
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Penyihir agung yang telah menguasai cabang-cabang sihir tingkat tinggi dan memahami teori arcane yang jarang diketahui.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Archmage** |
| **Class ID Database** | `CID: 34` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `Chronomancer` |
| **Peran Utama** | `Grand Elemental Archmage & Meteor Cataclysm` |
| **Pertumbuhan Stat Alami** | `+4 INT, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **10** | **75** | **32** | **20** | **25** | **25** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+4 INT, +1 DEX`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `475` | `Base 50 + (VIT 25 * 15) + (STR 10 * 5)` |
| **Max MP** | `620` | `Base 20 + (INT 75 * 8)` |
| **Max SP** | `165` | `Base 20 + (VIT 25 * 5) + (STR 10 * 2)` *(Preserved antar battle)* |
| **ATK** | `26` | `(STR 10 * 2) + (DEX 32 * 0.5)` |
| **DEF** | `47` | `Base 5 + (VIT 25 * 1.5) + (STR 10 * 0.5)` |
| **MAT** | `152` | `Base 2 + (INT 75 * 2)` |
| **MDF** | `115` | `Base 5 + (INT 75 * 1.2) + (VIT 25 * 0.8)` |
| **Action Speed** | `42` | `Base 5 + (AGI 25 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `91.4%` | `85% + (DEX 32 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `8.0%` | `2% + (AGI 25 * 0.2%) + (LUK 20 * 0.05%)` |
| **Critical Rate (CRI)** | `11.4%` | `3% + (DEX 32 * 0.2%) + (LUK 20 * 0.1%)` |
| **Critical Evasion (CEV)** | `5.5%` | `(LUK 20 * 0.15%) + (VIT 25 * 0.1%)` |
| **Critical Damage (CDMG)** | `159.4%` | `150% + (STR 10 * 0.3%) + (DEX 32 * 0.2%)` |
| **Guard Efficiency (GRD)** | `112.5%` | `100% + (VIT 25 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.75%` | `VIT 25 * 0.03%` |
| **MP Regen / Turn (MRG)** | `2.25%` | `INT 75 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.50%` | `3% + (AGI 25 * 0.04%) + (VIT 25 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Hellfire Cataclysm** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `60 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Burn (100%) | ⭐ **Eksklusif (Ultimate)** | Bencana api terlarang membakar seluruh musuh -> Burn. |
| **Lv 52** | **Absolute Zero** | `P2: Utility / Buff / Stance` | `Black Magic` / `Ice` | `60 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Freeze (100%) | ⭐ **Eksklusif (Ultimate)** | Titik nol mutlak membekukan musuh seketika -> Freeze. |
| **Lv 55** | **Judgement Thunderstorm** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `60 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Paralyze (100%) | ⭐ **Eksklusif (Ultimate)** | Badai petir penghakiman menyengat seluruh medan -> Paralyze. |
| **Lv 58** | **Aegis of the Archmage** | `P4: Breaker / Status Infliction` | `Black Magic` / `None` | `45 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Aegis of the Archmage` (`#502`) | Perisai agung penyihir: Imun damage sihir selama 1 turn. |
| **Lv 60** | **Apocalypse Meteorfall** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `85 MP` | Semua Musuh | `a.mat * 5.5 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hujan meteor kehancuran multi-elemen. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Archmage (T5)"]
    Current --> Next_Chronomancer ["Chronomancer"]
```
