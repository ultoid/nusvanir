---
title: Warrior
class_id: 2
tier: 2
branch: Jalur Fisik (Melee / Tank)
level_cap: 30
primary_role: Bruiser & Offense Frontliner
tags:
  - Class_Database
  - Tier_2
  - Fisik
---

# 🛡️ Database Kelas: Warrior
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Prajurit tangguh yang menempuh hidup di garis depan, mengandalkan kekuatan, daya tahan, dan keberanian dalam pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Warrior** |
| **Class ID Database** | `CID: 2` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Fighter` |
| **Promosi Lanjutan** | `Mercenary` |
| **Peran Utama** | `Bruiser & Offense Frontliner` |
| **Pertumbuhan Stat Alami** | `+2 STR, +1 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **18** | **2** | **7** | **5** | **8** | **12** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 STR, +1 VIT`
* **Kurva EXP Kelas:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `320` | `Base 50 + (VIT 12 * 15) + (STR 18 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `116` | `Base 20 + (VIT 12 * 5) + (STR 18 * 2)` *(Preserved antar battle)* |
| **ATK** | `39` | `(STR 18 * 2) + (DEX 7 * 0.5)` |
| **DEF** | `32` | `Base 5 + (VIT 12 * 1.5) + (STR 18 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `16` | `Base 5 + (INT 2 * 1.2) + (VIT 12 * 0.8)` |
| **Action Speed** | `17` | `Base 5 + (AGI 8 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.4%` | `85% + (DEX 7 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.9%` | `2% + (AGI 8 * 0.2%) + (LUK 5 * 0.05%)` |
| **Critical Rate (CRI)** | `4.9%` | `3% + (DEX 7 * 0.2%) + (LUK 5 * 0.1%)` |
| **Critical Evasion (CEV)** | `2.0%` | `(LUK 5 * 0.15%) + (VIT 12 * 0.1%)` |
| **Critical Damage (CDMG)** | `156.8%` | `150% + (STR 18 * 0.3%) + (DEX 7 * 0.2%)` |
| **Guard Efficiency (GRD)** | `106.0%` | `100% + (VIT 12 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.36%` | `VIT 12 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.56%` | `3% + (AGI 8 * 0.04%) + (VIT 12 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Sword`, `Sword`, `Axe`
* **Zirah & Pelindung:** `Heavy Armor`, `Basic Clothes`, `Light Shield`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 10** | **Heavy Impact** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `a.atk * 2.0 - b.def * 0.4` | - | 📜 `Scroll: Heavy Impact` (`#404`) | Tebasan menghujam bumi berdaya rusak masif. |
| **Lv 12** | **War Howl** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `16 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: War Howl` (`#405`) | Raungan tempur: Meningkatkan ATK dan DEF sebesar 15% (3 turn). |
| **Lv 15** | **Whirlwind Sweep** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `22 SP` | Semua Musuh | `a.atk * 1.5 - b.def * 0.4` | - | 📜 `Scroll: Whirlwind Sweep` (`#406`) | Putaran pedang beruntun menghantam seluruh musuh. |
| **Lv 18** | **Shield Breaker** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `20 SP` | 1 Musuh | `a.atk * 1.6 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Shield Breaker` (`#407`) | Menghantam tameng musuh -> Mengakibatkan Vulnerable. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Fighter ["Fighter"] --> Current ["Warrior (T2)"]
    Current --> Next_Mercenary ["Mercenary"]
```
