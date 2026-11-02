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
| **Pertumbuhan Stat Alami** | `+2 INT, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **9** | **5** | **4** | **3** | **3** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +1 DEX`
* **Kurva EXP Kelas:** `Tier 1` *(Batas Maksimum: Lv. 10)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `100` | `Base 50 + (VIT 3 * 15) + (STR 1 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `37` | `Base 20 + (VIT 3 * 5) + (STR 1 * 2)` *(Preserved antar battle)* |
| **ATK** | `3` | `(STR 1 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `9` | `Base 5 + (VIT 3 * 1.5) + (STR 1 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `17` | `Base 5 + (INT 9 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.8%` | `2% + (AGI 3 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.4%` | `3% + (DEX 5 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 4 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.3%` | `150% + (STR 1 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.18%` | `3% + (AGI 3 * 0.04%) + (VIT 3 * 0.02%)` |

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
