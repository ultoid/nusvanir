---
title: Beastmaster
class_id: 46
tier: 5
branch: Jalur Lincah (Ranged / Speed)
level_cap: 60
primary_role: Behemoth Commander & Primordial Beastmaster
tags:
  - Class_Database
  - Tier_5
  - Lincah
---

# 🛡️ Database Kelas: Beastmaster
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Penjinak makhluk yang membangun ikatan dengan binatang liar dan menjadikan kepercayaan sebagai kekuatan dalam pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Beastmaster** |
| **Class ID Database** | `CID: 46` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Ranger` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Behemoth Commander & Primordial Beastmaster` |
| **Pertumbuhan Stat Alami** | `+2 DEX, +2 VIT, +1 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **26** | **12** | **68** | **24** | **42** | **35** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 DEX, +2 VIT, +1 AGI`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `705` | `Base 50 + (VIT 35 * 15) + (STR 26 * 5)` |
| **Max MP** | `116` | `Base 20 + (INT 12 * 8)` |
| **Max SP** | `247` | `Base 20 + (VIT 35 * 5) + (STR 26 * 2)` *(Preserved antar battle)* |
| **ATK** | `149` | `(STR 26 * 2) + (DEX 68 * 0.5)` |
| **DEF** | `70` | `Base 5 + (VIT 35 * 1.5) + (STR 26 * 0.5)` |
| **MAT** | `26` | `Base 2 + (INT 12 * 2)` |
| **MDF** | `47` | `Base 5 + (INT 12 * 1.2) + (VIT 35 * 0.8)` |
| **Action Speed** | `68` | `Base 5 + (AGI 42 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `98.6%` | `85% + (DEX 68 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `11.6%` | `2% + (AGI 42 * 0.2%) + (LUK 24 * 0.05%)` |
| **Critical Rate (CRI)** | `19.0%` | `3% + (DEX 68 * 0.2%) + (LUK 24 * 0.1%)` |
| **Critical Evasion (CEV)** | `7.1%` | `(LUK 24 * 0.15%) + (VIT 35 * 0.1%)` |
| **Critical Damage (CDMG)** | `171.4%` | `150% + (STR 26 * 0.3%) + (DEX 68 * 0.2%)` |
| **Guard Efficiency (GRD)** | `117.5%` | `100% + (VIT 35 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.05%` | `VIT 35 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.36%` | `INT 12 * 0.03%` |
| **SP Regen / Turn (TRG)** | `5.38%` | `3% + (AGI 42 * 0.04%) + (VIT 35 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Bow`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Call of Lupine** | `P1: Single Target Finisher` | `Summon` / `Neutral` | `35 SP` | 1 Musuh | `a.atk * 3.2 - b.def * 0.1` | Bleed (100%) | 📜 `Scroll: Call of Lupine` (`#560`) | Komando serigala buas menerkam mangsa -> Bleed. |
| **Lv 52** | **Falcon Strike** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `32 SP` | 1 Musuh | `a.atk * 3.0 - b.def * 0.1` | Blind (100%) | 📜 `Scroll: Falcon Strike` (`#561`) | Serangan rajawali menukik membutakan musuh -> Blind. |
| **Lv 55** | **Wild Stride Aura** | `P3: Multi-Target AoE` | `Skill` / `None` | `30 SP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Wild Stride Aura` (`#562`) | Aura keliaran alam: Meningkatkan ATK dan AGI party +25%. |
| **Lv 58** | **Behemoth Command** | `P4: Breaker / Status Infliction` | `Summon` / `Neutral` | `45 SP` | Semua Musuh | `a.atk * 3.8 - b.def * 0.1` | - | 📜 `Scroll: Behemoth Command` (`#563`) | Auman monster purba meremukkan seluruh lawan. |
| **Lv 60** | **Wrath of the Wild Primordial** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `60 SP` | Semua Musuh | `a.atk * 5.5 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Amarah satwa liar primordial menginjak-injak musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Ranger ["Ranger"] --> Current ["Beastmaster (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
