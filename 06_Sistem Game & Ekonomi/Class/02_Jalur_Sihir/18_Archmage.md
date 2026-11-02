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
| **Pertumbuhan Stat Alami** | `+2.0 INT, +1.4 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **10** | **7** | **4** | **6** | **5** |
| **Grade Evaluasi** | **Grade D** | **Grade S** | **Grade B** | **Grade C** | **Grade B** | **Grade C** |
| **Growth Rate Alami** | `+0.4/Lv` | `+2.0/Lv` | `+1.4/Lv` | `+0.8/Lv` | `+1.2/Lv` | `+1.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 INT, +1.4 DEX`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `135` | `Base 50 + (VIT 5 * 15) + (STR 2 * 5)` |
| **Max MP** | `100` | `Base 20 + (INT 10 * 8)` |
| **Max SP** | `49` | `Base 20 + (VIT 5 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `5` | `(STR 2 * 2) + (DEX 7 * 0.5)` |
| **DEF** | `13` | `Base 5 + (VIT 5 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `22` | `Base 2 + (INT 10 * 2)` |
| **MDF** | `21` | `Base 5 + (INT 10 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `14` | `Base 5 + (AGI 6 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.4%` | `85% + (DEX 7 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.4%` | `2% + (AGI 6 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.8%` | `3% + (DEX 7 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.1%` | `(LUK 4 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.0%` | `150% + (STR 2 * 0.3%) + (DEX 7 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.30%` | `INT 10 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.34%` | `3% + (AGI 6 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Hellfire Cataclysm** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `60 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Burn (100%) | ⭐ **Eksklusif (Ultimate)** | Bencana api terlarang membakar seluruh musuh -> Burn. |
| **Lv 8** | **Absolute Zero** | `P2: Utility / Buff / Stance` | `Black Magic` / `Ice` | `60 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Freeze (100%) | ⭐ **Eksklusif (Ultimate)** | Titik nol mutlak membekukan musuh seketika -> Freeze. |
| **Lv 20** | **Apocalypse Meteorfall** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `85 MP` | Semua Musuh | `a.mat * 5.5 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hujan meteor kehancuran multi-elemen. |
| **Lv 32** | **Judgement Thunderstorm** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `60 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Paralyze (100%) | ⭐ **Eksklusif (Ultimate)** | Badai petir penghakiman menyengat seluruh medan -> Paralyze. |
| **Lv 45** | **Aegis of the Archmage** | `P4: Breaker / Status Infliction` | `Black Magic` / `None` | `45 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Aegis of the Archmage` (`#502`) | Perisai agung penyihir: Imun damage sihir selama 1 turn. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Archmage (T5)"]
    Current --> Next_Chronomancer ["Chronomancer"]
```
