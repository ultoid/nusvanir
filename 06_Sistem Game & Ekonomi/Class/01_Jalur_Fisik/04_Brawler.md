---
title: Brawler
class_id: 4
tier: 2
branch: Jalur Fisik (Melee / Tank)
level_cap: 30
primary_role: Combo Striker & Dodge Fighter
tags:
  - Class_Database
  - Tier_2
  - Fisik
---

# 🛡️ Database Kelas: Brawler
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Petarung keras yang mengandalkan tinju, refleks, dan ketangguhan tubuh untuk menaklukkan lawan dari jarak dekat.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Brawler** |
| **Class ID Database** | `CID: 4` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Fighter` |
| **Promosi Lanjutan** | `Martial Artist` |
| **Peran Utama** | `Combo Striker & Dodge Fighter` |
| **Pertumbuhan Stat Alami** | `+1.0 STR, +1.0 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **5** | **1** | **3** | **2** | **5** | **3** |
| **Grade Evaluasi** | **Grade C** | **Grade E** | **Grade D** | **Grade D** | **Grade C** | **Grade D** |
| **Growth Rate Alami** | `+1.0/Lv` | `+0.2/Lv` | `+0.6/Lv` | `+0.4/Lv` | `+1.0/Lv` | `+0.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.0 STR, +1.0 AGI`
* **Kurva EXP & Batas Level:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `120` | `Base 50 + (VIT 3 * 15) + (STR 5 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `45` | `Base 20 + (VIT 3 * 5) + (STR 5 * 2)` *(Preserved antar battle)* |
| **ATK** | `11` | `(STR 5 * 2) + (DEX 3 * 0.5)` |
| **DEF** | `11` | `Base 5 + (VIT 3 * 1.5) + (STR 5 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `8` | `Base 5 + (INT 1 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `12` | `Base 5 + (AGI 5 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.6%` | `85% + (DEX 3 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.1%` | `2% + (AGI 5 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `3.8%` | `3% + (DEX 3 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.6%` | `(LUK 2 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.1%` | `150% + (STR 5 * 0.3%) + (DEX 3 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.26%` | `3% + (AGI 5 * 0.04%) + (VIT 3 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Gloves`, `Spear`
* **Zirah & Pelindung:** `Basic Clothes`, `Light Armor`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Flurry Punches** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `(a.atk * 0.7 - b.def * 0.1) * 3` | - | 📜 `Scroll: Flurry Punches` (`#444`) | 3 rentetan pukulan cepat beruntun. |
| **Lv 5** | **Adrenaline Surge** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `15 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Adrenaline Surge` (`#445`) | Lonjakan adrenalin: Memulihkan 25% Max SP seketika. |
| **Lv 10** | **Chi Blast** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `16 SP` | 1 Musuh | `a.atk * 1.8 - b.def * 0.2` | - | 📜 `Scroll: Chi Blast` (`#446`) | Tembakan hawa chi jarak dekat mengabaikan 20% DEF. |
| **Lv 18** | **Nerve Strike** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `20 SP` | 1 Musuh | `a.atk * 1.5 - b.def * 0.3` | Paralyze (100%) | 📜 `Scroll: Nerve Strike` (`#447`) | Menotok saraf musuh -> Mengakibatkan Paralyze. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Fighter ["Fighter"] --> Current ["Brawler (T2)"]
    Current --> Next_Martial_Artist ["Martial Artist"]
```
