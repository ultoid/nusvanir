---
title: Mercenary
class_id: 5
tier: 3
branch: Jalur Fisik (Melee / Tank)
level_cap: 40
primary_role: Heavy Aggressive Bruiser
tags:
  - Class_Database
  - Tier_3
  - Fisik
---

# 🛡️ Database Kelas: Mercenary
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 3` | **Batas Level:** `Lv. 1 – 40`

Prajurit bayaran berpengalaman yang hidup dari kontrak, perang, dan kemampuan beradaptasi di medan yang tak menentu.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Mercenary** |
| **Class ID Database** | `CID: 5` |
| **Tier Penguasaan** | `Tier 3` *(Level Cap: Lv. 40)* |
| **Promosi Dari** | `Warrior` |
| **Promosi Lanjutan** | `Champion` |
| **Peran Utama** | `Heavy Aggressive Bruiser` |
| **Pertumbuhan Stat Alami** | `+2 STR, +1 VIT, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **34** | **3** | **14** | **8** | **14** | **22** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 STR, +1 VIT, +1 DEX`
* **Kurva EXP Kelas:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `550` | `Base 50 + (VIT 22 * 15) + (STR 34 * 5)` |
| **Max MP** | `44` | `Base 20 + (INT 3 * 8)` |
| **Max SP** | `198` | `Base 20 + (VIT 22 * 5) + (STR 34 * 2)` *(Preserved antar battle)* |
| **ATK** | `75` | `(STR 34 * 2) + (DEX 14 * 0.5)` |
| **DEF** | `55` | `Base 5 + (VIT 22 * 1.5) + (STR 34 * 0.5)` |
| **MAT** | `8` | `Base 2 + (INT 3 * 2)` |
| **MDF** | `25` | `Base 5 + (INT 3 * 1.2) + (VIT 22 * 0.8)` |
| **Action Speed** | `26` | `Base 5 + (AGI 14 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `87.8%` | `85% + (DEX 14 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `5.2%` | `2% + (AGI 14 * 0.2%) + (LUK 8 * 0.05%)` |
| **Critical Rate (CRI)** | `6.6%` | `3% + (DEX 14 * 0.2%) + (LUK 8 * 0.1%)` |
| **Critical Evasion (CEV)** | `3.4%` | `(LUK 8 * 0.15%) + (VIT 22 * 0.1%)` |
| **Critical Damage (CDMG)** | `163.0%` | `150% + (STR 34 * 0.3%) + (DEX 14 * 0.2%)` |
| **Guard Efficiency (GRD)** | `111.0%` | `100% + (VIT 22 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.66%` | `VIT 22 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.09%` | `INT 3 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.00%` | `3% + (AGI 14 * 0.04%) + (VIT 22 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Sword`, `Axe`
* **Zirah & Pelindung:** `Heavy Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 20** | **Brutal Cleave** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `26 SP` | 1 Musuh | `a.atk * 2.6 - b.def * 0.3` | Bleed (100%) | 📜 `Scroll: Brutal Cleave` (`#408`) | Tebasan brutal senjata berbilah -> Mengakibatkan Bleed (Pendarahan). |
| **Lv 22** | **Bloodlust Rage** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `22 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Bloodlust Rage` (`#409`) | Memasuki amarah tempur: Lifesteal memulihkan 15% damage dealt. |
| **Lv 25** | **Cyclone Rupture** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `30 SP` | Semua Musuh | `a.atk * 2.0 - b.def * 0.3` | Bleed (100%) | 📜 `Scroll: Cyclone Rupture` (`#410`) | Tebasan topan melukai seluruh musuh -> Mengakibatkan Bleed. |
| **Lv 28** | **Bone Crusher** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `28 SP` | 1 Musuh | `a.atk * 2.2 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Bone Crusher` (`#411`) | Menghancurkan tulang pelindung musuh -> Mengakibatkan Vulnerable. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Warrior ["Warrior"] --> Current ["Mercenary (T3)"]
    Current --> Next_Champion ["Champion"]
```
