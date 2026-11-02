---
title: Apprentice
class_id: 17
tier: 1
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 10
primary_role: Inisiat Sihir Arcane Pemula
tags:
  - Class_Database
  - Tier_1
  - Sihir
---

# 🛡️ Database Kelas: Apprentice
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 1` | **Batas Level:** `Lv. 1 – 10`

Pemula dalam seni sihir yang baru mempelajari cara memahami mana, mantra, dan aturan dasar kekuatan gaib.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Apprentice** |
| **Class ID Database** | `CID: 17` |
| **Tier Penguasaan** | `Tier 1` *(Level Cap: Lv. 10)* |
| **Promosi Dari** | `—` |
| **Promosi Lanjutan** | `Magician, Acolyte, Occultist` |
| **Peran Utama** | `Inisiat Sihir Arcane Pemula` |
| **Pertumbuhan Stat Alami** | `+0.8 INT, +0.6 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **1** | **4** | **3** | **2** | **2** | **2** |
| **Grade Evaluasi** | **Grade E** | **Grade C** | **Grade D** | **Grade D** | **Grade D** | **Grade D** |
| **Growth Rate Alami** | `+0.2/Lv` | `+0.8/Lv` | `+0.6/Lv` | `+0.4/Lv` | `+0.4/Lv` | `+0.4/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+0.8 INT, +0.6 DEX`
* **Kurva EXP & Batas Level:** `Tier 1` *(Batas Maksimum: Lv. 10)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `85` | `Base 50 + (VIT 2 * 15) + (STR 1 * 5)` |
| **Max MP** | `52` | `Base 20 + (INT 4 * 8)` |
| **Max SP** | `32` | `Base 20 + (VIT 2 * 5) + (STR 1 * 2)` *(Preserved antar battle)* |
| **ATK** | `2` | `(STR 1 * 2) + (DEX 3 * 0.5)` |
| **DEF** | `8` | `Base 5 + (VIT 2 * 1.5) + (STR 1 * 0.5)` |
| **MAT** | `10` | `Base 2 + (INT 4 * 2)` |
| **MDF** | `10` | `Base 5 + (INT 4 * 1.2) + (VIT 2 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.6%` | `85% + (DEX 3 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.5%` | `2% + (AGI 2 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `3.8%` | `3% + (DEX 3 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.5%` | `(LUK 2 * 0.15%) + (VIT 2 * 0.1%)` |
| **Critical Damage (CDMG)** | `150.9%` | `150% + (STR 1 * 0.3%) + (DEX 3 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.0%` | `100% + (VIT 2 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.06%` | `VIT 2 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.12%` | `INT 4 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.12%` | `3% + (AGI 2 * 0.04%) + (VIT 2 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `White Magic`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Arcane Bolt** | `P1: Single Target Finisher` | `Black Magic` / `Neutral` | `5 MP` | 1 Musuh | `a.mat * 1.4 - b.mdf * 0.4` | - | 📜 `Scroll: Arcane Bolt` (`#458`) | Tembakan proyektil sihir murni. |
| **Lv 3** | **Cinder Spark** | `P2: Utility / Buff / Stance` | `Black Magic` / `Fire` | `6 MP` | 1 Musuh | `a.mat * 1.3 - b.mdf * 0.4` | Burn (100%) | 📜 `Scroll: Cinder Spark` (`#459`) | Percikan api panas -> Mengakibatkan Burn. |
| **Lv 5** | **Frost Touch** | `P3: Multi-Target AoE` | `Black Magic` / `Ice` | `6 MP` | 1 Musuh | `a.mat * 1.3 - b.mdf * 0.4` | Slow (100%) | 📜 `Scroll: Frost Touch` (`#460`) | Sentuhan hawa beku -> Mengakibatkan Slow. |
| **Lv 7** | **Mana Barrier** | `P4: Breaker / Status Infliction` | `Black Magic` / `None` | `10 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Mana Barrier` (`#461`) | Perisai mana: Mengurangi magic damage diterima -25%. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Origin ["Awal Petualangan"] --> Current ["Apprentice (T1)"]
    Current --> Next_Magician ["Magician"]
    Current --> Next_Acolyte ["Acolyte"]
    Current --> Next_Occultist ["Occultist"]
```
