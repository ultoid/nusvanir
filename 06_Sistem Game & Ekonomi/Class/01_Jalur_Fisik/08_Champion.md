---
title: Champion
class_id: 8
tier: 4
branch: Jalur Fisik (Melee / Tank)
level_cap: 50
primary_role: Offensive Juggernaut Tank
tags:
  - Class_Database
  - Tier_4
  - Fisik
---

# 🛡️ Database Kelas: Champion
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Pejuang unggulan yang dikenal karena keberanian, ketangguhan, dan kemenangan yang ditempa dari banyak pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Champion** |
| **Class ID Database** | `CID: 8` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mercenary` |
| **Promosi Lanjutan** | `Berserker` |
| **Peran Utama** | `Offensive Juggernaut Tank` |
| **Pertumbuhan Stat Alami** | `+2 VIT, +2 STR, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **52** | **5** | **20** | **12** | **18** | **50** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 VIT, +2 STR, +1 DEX`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `1060` | `Base 50 + (VIT 50 * 15) + (STR 52 * 5)` |
| **Max MP** | `60` | `Base 20 + (INT 5 * 8)` |
| **Max SP** | `374` | `Base 20 + (VIT 50 * 5) + (STR 52 * 2)` *(Preserved antar battle)* |
| **ATK** | `114` | `(STR 52 * 2) + (DEX 20 * 0.5)` |
| **DEF** | `106` | `Base 5 + (VIT 50 * 1.5) + (STR 52 * 0.5)` |
| **MAT** | `12` | `Base 2 + (INT 5 * 2)` |
| **MDF** | `51` | `Base 5 + (INT 5 * 1.2) + (VIT 50 * 0.8)` |
| **Action Speed** | `32` | `Base 5 + (AGI 18 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.0%` | `85% + (DEX 20 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `6.2%` | `2% + (AGI 18 * 0.2%) + (LUK 12 * 0.05%)` |
| **Critical Rate (CRI)** | `8.2%` | `3% + (DEX 20 * 0.2%) + (LUK 12 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.8%` | `(LUK 12 * 0.15%) + (VIT 50 * 0.1%)` |
| **Critical Damage (CDMG)** | `169.6%` | `150% + (STR 52 * 0.3%) + (DEX 20 * 0.2%)` |
| **Guard Efficiency (GRD)** | `125.0%` | `100% + (VIT 50 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.50%` | `VIT 50 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.15%` | `INT 5 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.72%` | `3% + (AGI 18 * 0.04%) + (VIT 50 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`, `Axe`
* **Zirah & Pelindung:** `Heavy Armor`, `Basic Clothes`, `Light Shield`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 35** | **Sovereign Execution** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `36 SP` | 1 Musuh | `a.atk * 3.4 - b.def * 0.2` | - | 📜 `Scroll: Sovereign Execution` (`#412`) | Tebasan algojo kerajaan berdaya hancur dahsyat. |
| **Lv 38** | **King's Dominion** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `30 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: King's Dominion` (`#413`) | Wibawa sang raja: Meningkatkan ATK & DEF party sebesar 20% (3 turn). |
| **Lv 40** | **Kingdom's Wrath** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `42 SP` | Semua Musuh | `a.atk * 2.8 - b.def * 0.2` | - | 📜 `Scroll: Kingdom's Wrath` (`#414`) | Tebasan badai kerajaan menghancurkan seluruh barisan musuh. |
| **Lv 42** | **Colossus Shatter** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `38 SP` | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Colossus Shatter` (`#415`) | Menembus 50% DEF musuh -> Mengakibatkan Vulnerable. |
| **Lv 45** | **Mandala Execution** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `55 SP` | 1 Musuh | `a.atk * 5.0 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tebasan penghakiman mandala dengan garansi Critical. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mercenary ["Mercenary"] --> Current ["Champion (T4)"]
    Current --> Next_Berserker ["Berserker"]
```
