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
| **Pertumbuhan Stat Alami** | `+1.6 STR, +1.2 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **8** | **1** | **4** | **2** | **3** | **6** |
| **Grade Evaluasi** | **Grade A** | **Grade E** | **Grade C** | **Grade D** | **Grade D** | **Grade B** |
| **Growth Rate Alami** | `+1.6/Lv` | `+0.2/Lv` | `+0.8/Lv` | `+0.4/Lv` | `+0.6/Lv` | `+1.2/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.6 STR, +1.2 VIT`
* **Kurva EXP & Batas Level:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `180` | `Base 50 + (VIT 6 * 15) + (STR 8 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `66` | `Base 20 + (VIT 6 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `18` | `(STR 8 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `18` | `Base 5 + (VIT 6 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `10` | `Base 5 + (INT 1 * 1.2) + (VIT 6 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.7%` | `2% + (AGI 3 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `4.0%` | `3% + (DEX 4 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 2 * 0.15%) + (VIT 6 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.2%` | `150% + (STR 8 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.0%` | `100% + (VIT 6 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.18%` | `VIT 6 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.24%` | `3% + (AGI 3 * 0.04%) + (VIT 6 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Sword`, `Axe`
* **Zirah & Pelindung:** `Heavy Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Brutal Cleave** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `26 SP` | 1 Musuh | `a.atk * 2.6 - b.def * 0.3` | Bleed (100%) | 📜 `Scroll: Brutal Cleave` (`#408`) | Tebasan brutal senjata berbilah -> Mengakibatkan Bleed (Pendarahan). |
| **Lv 6** | **Bloodlust Rage** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `22 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Bloodlust Rage` (`#409`) | Memasuki amarah tempur: Lifesteal memulihkan 15% damage dealt. |
| **Lv 12** | **Cyclone Rupture** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `30 SP` | Semua Musuh | `a.atk * 2.0 - b.def * 0.3` | Bleed (100%) | 📜 `Scroll: Cyclone Rupture` (`#410`) | Tebasan topan melukai seluruh musuh -> Mengakibatkan Bleed. |
| **Lv 22** | **Bone Crusher** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `28 SP` | 1 Musuh | `a.atk * 2.2 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Bone Crusher` (`#411`) | Menghancurkan tulang pelindung musuh -> Mengakibatkan Vulnerable. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Warrior ["Warrior"] --> Current ["Mercenary (T3)"]
    Current --> Next_Champion ["Champion"]
```
