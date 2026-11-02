---
title: Assassin
class_id: 45
tier: 4
branch: Jalur Lincah (Ranged / Speed)
level_cap: 50
primary_role: Lethal Shadow & Poison Assassin
tags:
  - Class_Database
  - Tier_4
  - Lincah
---

# 🛡️ Database Kelas: Assassin
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Pembunuh terlatih yang menjadikan kesunyian, ketepatan, dan kejutan sebagai bagian utama dari setiap tugasnya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Assassin** |
| **Class ID Database** | `CID: 45` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Rogue` |
| **Promosi Lanjutan** | `Shadow Walker` |
| **Peran Utama** | `Lethal Shadow & Poison Assassin` |
| **Pertumbuhan Stat Alami** | `+2 AGI, +2 DEX, +1 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **20** | **6** | **40** | **32** | **52** | **16** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 AGI, +2 DEX, +1 LUK`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `390` | `Base 50 + (VIT 16 * 15) + (STR 20 * 5)` |
| **Max MP** | `68` | `Base 20 + (INT 6 * 8)` |
| **Max SP** | `140` | `Base 20 + (VIT 16 * 5) + (STR 20 * 2)` *(Preserved antar battle)* |
| **ATK** | `90` | `(STR 20 * 2) + (DEX 40 * 0.5)` |
| **DEF** | `39` | `Base 5 + (VIT 16 * 1.5) + (STR 20 * 0.5)` |
| **MAT** | `14` | `Base 2 + (INT 6 * 2)` |
| **MDF** | `24` | `Base 5 + (INT 6 * 1.2) + (VIT 16 * 0.8)` |
| **Action Speed** | `83` | `Base 5 + (AGI 52 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `93.0%` | `85% + (DEX 40 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `14.0%` | `2% + (AGI 52 * 0.2%) + (LUK 32 * 0.05%)` |
| **Critical Rate (CRI)** | `14.2%` | `3% + (DEX 40 * 0.2%) + (LUK 32 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.4%` | `(LUK 32 * 0.15%) + (VIT 16 * 0.1%)` |
| **Critical Damage (CDMG)** | `164.0%` | `150% + (STR 20 * 0.3%) + (DEX 40 * 0.2%)` |
| **Guard Efficiency (GRD)** | `108.0%` | `100% + (VIT 16 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.48%` | `VIT 16 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.18%` | `INT 6 * 0.03%` |
| **SP Regen / Turn (TRG)** | `5.40%` | `3% + (AGI 52 * 0.04%) + (VIT 16 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 35** | **Shadow Execution** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `35 SP` | 1 Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Shadow Execution` (`#575`) | Tikaman maut ke titik vital dengan garansi Critical. |
| **Lv 38** | **Shadow Clone Trick** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `28 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Shadow Clone Trick` (`#576`) | Bayangan ilusi: Menghindar 100% dari serangan musuh berikutnya. |
| **Lv 40** | **Abyssal Plague** | `P3: Multi-Target AoE` | `Skill` / `Dark` | `36 SP` | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Poison (100%) | 📜 `Scroll: Abyssal Plague` (`#577`) | Racun kutukan jurang maut -> Mengakibatkan Poison & Curse. |
| **Lv 42** | **Toxic Fog** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `34 SP` | Semua Musuh | *Non-Damage / Buff* | Blind (100%) | 📜 `Scroll: Toxic Fog` (`#578`) | Kabut racun pekat -> Mengakibatkan Blind & Poison ke seluruh musuh. |
| **Lv 45** | **Omnislash Shadow Dance** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `55 SP` | Semua Musuh | `a.atk * 4.8 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Berpindah di antara bayangan menebas seisi ruangan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Rogue ["Rogue"] --> Current ["Assassin (T4)"]
    Current --> Next_Shadow_Walker ["Shadow Walker"]
```
