---
title: Priest
class_id: 32
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: High Priest of Sanctuary & Rebirth Healer
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Priest
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Rohaniwan tinggi yang menguasai doa dan mukjizat untuk menyembuhkan, melindungi, dan menuntun para pengikutnya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Priest** |
| **Class ID Database** | `CID: 32` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Cleric` |
| **Promosi Lanjutan** | `High Priest` |
| **Peran Utama** | `High Priest of Sanctuary & Rebirth Healer` |
| **Pertumbuhan Stat Alami** | `+2 INT, +2 VIT, +1 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **8** | **58** | **20** | **18** | **16** | **40** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +2 VIT, +1 LUK`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `690` | `Base 50 + (VIT 40 * 15) + (STR 8 * 5)` |
| **Max MP** | `484` | `Base 20 + (INT 58 * 8)` |
| **Max SP** | `236` | `Base 20 + (VIT 40 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `18` | `(STR 8 * 2) + (DEX 20 * 0.5)` |
| **DEF** | `69` | `Base 5 + (VIT 40 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `118` | `Base 2 + (INT 58 * 2)` |
| **MDF** | `106` | `Base 5 + (INT 58 * 1.2) + (VIT 40 * 0.8)` |
| **Action Speed** | `29` | `Base 5 + (AGI 16 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.0%` | `85% + (DEX 20 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `6.1%` | `2% + (AGI 16 * 0.2%) + (LUK 18 * 0.05%)` |
| **Critical Rate (CRI)** | `8.8%` | `3% + (DEX 20 * 0.2%) + (LUK 18 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.7%` | `(LUK 18 * 0.15%) + (VIT 40 * 0.1%)` |
| **Critical Damage (CDMG)** | `156.4%` | `150% + (STR 8 * 0.3%) + (DEX 20 * 0.2%)` |
| **Guard Efficiency (GRD)** | `120.0%` | `100% + (VIT 40 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.20%` | `VIT 40 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.74%` | `INT 58 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.44%` | `3% + (AGI 16 * 0.04%) + (VIT 40 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 32** | **Sanctified Benediction** | `P1: Single Target Finisher` | `White Magic` / `Holy` | `38 MP` | Semua Kawan | `a.mat * 3.0 + 200` | - | 📜 `Scroll: Sanctified Benediction` (`#518`) | Berkah suci agung memulihkan HP seluruh party. |
| **Lv 35** | **Radiant Salvation** | `P2: Utility / Buff / Stance` | `White Magic` / `Holy` | `42 MP` | 1 Kawan | `a.mat * 6.0 + 400` | - | 📜 `Scroll: Radiant Salvation` (`#519`) | Penyelamatan jiwa memulihkan HP penuh 1 kawan. |
| **Lv 38** | **Holy Mute** | `P3: Multi-Target AoE` | `White Magic` / `Holy` | `24 MP` | Semua Musuh | `a.mat * 1.8 - b.mdf * 0.2` | Silence (100%) | 📜 `Scroll: Holy Mute` (`#520`) | Kutukan suci menyegel seluruh sihir musuh -> Silence. |
| **Lv 40** | **Sanctified Absolution** | `P4: Breaker / Status Infliction` | `White Magic` / `None` | `36 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Sanctified Absolution` (`#521`) | Membersihkan seluruh status buruk pada seluruh party! |
| **Lv 45** | **Arise** | `P5: Jurus Pamungkas (Ultimate)` | `White Magic` / `None` | `65 MP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Arise` (`#522`) | Membangkitkan kawan langsung dengan 100% HP penuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Cleric ["Cleric"] --> Current ["Priest (T4)"]
    Current --> Next_High_Priest ["High Priest"]
```
