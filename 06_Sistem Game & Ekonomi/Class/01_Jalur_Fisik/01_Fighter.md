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
| **Pertumbuhan Stat Alami** | `+0.8 STR, +0.6 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **4** | **1** | **2** | **1** | **2** | **3** |
| **Grade Evaluasi** | **Grade C** | **Grade E** | **Grade D** | **Grade E** | **Grade D** | **Grade D** |
| **Growth Rate Alami** | `+0.8/Lv` | `+0.2/Lv` | `+0.4/Lv` | `+0.2/Lv` | `+0.4/Lv` | `+0.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+0.8 STR, +0.6 VIT`
* **Kurva EXP & Batas Level:** `Tier 1` *(Batas Maksimum: Lv. 10)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `115` | `Base 50 + (VIT 3 * 15) + (STR 4 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `43` | `Base 20 + (VIT 3 * 5) + (STR 4 * 2)` *(Preserved antar battle)* |
| **ATK** | `9` | `(STR 4 * 2) + (DEX 2 * 0.5)` |
| **DEF** | `11` | `Base 5 + (VIT 3 * 1.5) + (STR 4 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `8` | `Base 5 + (INT 1 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.4%` | `85% + (DEX 2 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.4%` | `2% + (AGI 2 * 0.2%) + (LUK 1 * 0.05%)` |
| **Critical Rate (CRI)** | `3.5%` | `3% + (DEX 2 * 0.2%) + (LUK 1 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.5%` | `(LUK 1 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.6%` | `150% + (STR 4 * 0.3%) + (DEX 2 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.14%` | `3% + (AGI 2 * 0.04%) + (VIT 3 * 0.02%)` |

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
