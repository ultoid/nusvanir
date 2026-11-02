---
title: Fighter
class_id: 1
tier: 1
branch: Jalur Fisik (Melee / Tank)
level_cap: 10
primary_role: Petarung Melee Serbaguna
tags:
  - Class_Database
  - Tier_1
  - Fisik
---

# 🛡️ Database Kelas: Fighter
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 1` | **Batas Level:** `Lv. 1 – 10`

Petarung yang mengandalkan keberanian, latihan dasar, dan naluri tempur untuk menghadapi bahaya Nusvanir.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Fighter** |
| **Class ID Database** | `CID: 1` |
| **Tier Penguasaan** | `Tier 1` *(Level Cap: Lv. 10)* |
| **Promosi Dari** | `—` |
| **Promosi Lanjutan** | `Warrior, Squire, Brawler` |
| **Peran Utama** | `Petarung Melee Serbaguna` |
| **Pertumbuhan Stat Alami** | `+2 STR, +1 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **9** | **1** | **3** | **4** | **4** | **7** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 STR, +1 VIT`
* **Kurva EXP Kelas:** `Tier 1` *(Batas Maksimum: Lv. 10)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `200` | `Base 50 + (VIT 7 * 15) + (STR 9 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `73` | `Base 20 + (VIT 7 * 5) + (STR 9 * 2)` *(Preserved antar battle)* |
| **ATK** | `19` | `(STR 9 * 2) + (DEX 3 * 0.5)` |
| **DEF** | `19` | `Base 5 + (VIT 7 * 1.5) + (STR 9 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `11` | `Base 5 + (INT 1 * 1.2) + (VIT 7 * 0.8)` |
| **Action Speed** | `11` | `Base 5 + (AGI 4 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.6%` | `85% + (DEX 3 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.0%` | `2% + (AGI 4 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.0%` | `3% + (DEX 3 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.3%` | `(LUK 4 * 0.15%) + (VIT 7 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.3%` | `150% + (STR 9 * 0.3%) + (DEX 3 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.5%` | `100% + (VIT 7 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.21%` | `VIT 7 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.30%` | `3% + (AGI 4 * 0.04%) + (VIT 7 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`, `Long Sword`, `Gloves`, `Spear`, `Axe`
* **Zirah & Pelindung:** `Basic Clothes`, `Light Armor`, `Light Shield`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Power Strike** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `12 SP` | 1 Musuh | `a.atk * 1.5 - b.def * 0.5` | - | 📜 `Scroll: Power Strike` (`#400`) | Hantaman pedang dasar berdaya serang fisik tinggi. |
| **Lv 3** | **Battle Cry** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `10 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Battle Cry` (`#401`) | Memicu teriakan tempur: Meningkatkan ATK sebesar 20% selama 3 turn. |
| **Lv 5** | **Wide Slash** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `15 SP` | Semua Musuh | `a.atk * 1.1 - b.def * 0.5` | - | 📜 `Scroll: Wide Slash` (`#402`) | Ayunan melingkar menghantam seluruh musuh. |
| **Lv 7** | **Sunder Armor** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `14 SP` | 1 Musuh | `a.atk * 1.2 - b.def * 0.2` | Vulnerable (100%) | 📜 `Scroll: Sunder Armor` (`#403`) | Menghancurkan zirah musuh -> Mengakibatkan Vulnerable (Damage +30%). |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Origin ["Awal Petualangan"] --> Current ["Fighter (T1)"]
    Current --> Next_Warrior ["Warrior"]
    Current --> Next_Squire ["Squire"]
    Current --> Next_Brawler ["Brawler"]
```
