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
| **Pertumbuhan Stat Alami** | `+1 STR, +1 AGI, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **14** | **2** | **8** | **6** | **14** | **8** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+1 STR, +1 AGI, +1 DEX`
* **Kurva EXP Kelas:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `240` | `Base 50 + (VIT 8 * 15) + (STR 14 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `88` | `Base 20 + (VIT 8 * 5) + (STR 14 * 2)` *(Preserved antar battle)* |
| **ATK** | `32` | `(STR 14 * 2) + (DEX 8 * 0.5)` |
| **DEF** | `24` | `Base 5 + (VIT 8 * 1.5) + (STR 14 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `13` | `Base 5 + (INT 2 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `26` | `Base 5 + (AGI 14 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.6%` | `85% + (DEX 8 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `5.1%` | `2% + (AGI 14 * 0.2%) + (LUK 6 * 0.05%)` |
| **Critical Rate (CRI)** | `5.2%` | `3% + (DEX 8 * 0.2%) + (LUK 6 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.7%` | `(LUK 6 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `155.8%` | `150% + (STR 14 * 0.3%) + (DEX 8 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.72%` | `3% + (AGI 14 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Gloves`, `Spear`
* **Zirah & Pelindung:** `Basic Clothes`, `Light Armor`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 10** | **Flurry Punches** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `(a.atk * 0.7 - b.def * 0.1) * 3` | - | 📜 `Scroll: Flurry Punches` (`#444`) | 3 rentetan pukulan cepat beruntun. |
| **Lv 12** | **Adrenaline Surge** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `15 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Adrenaline Surge` (`#445`) | Lonjakan adrenalin: Memulihkan 25% Max SP seketika. |
| **Lv 15** | **Chi Blast** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `16 SP` | 1 Musuh | `a.atk * 1.8 - b.def * 0.2` | - | 📜 `Scroll: Chi Blast` (`#446`) | Tembakan hawa chi jarak dekat mengabaikan 20% DEF. |
| **Lv 18** | **Nerve Strike** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `20 SP` | 1 Musuh | `a.atk * 1.5 - b.def * 0.3` | Paralyze (100%) | 📜 `Scroll: Nerve Strike` (`#447`) | Menotok saraf musuh -> Mengakibatkan Paralyze. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Fighter ["Fighter"] --> Current ["Brawler (T2)"]
    Current --> Next_Martial_Artist ["Martial Artist"]
```
