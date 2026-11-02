---
title: Occultist
class_id: 20
tier: 2
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 30
primary_role: Dark Hexer & Siphon Caster
tags:
  - Class_Database
  - Tier_2
  - Sihir
---

# 🛡️ Database Kelas: Occultist
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Praktisi ilmu terlarang yang mencari kekuatan dari ritual, rahasia kuno, dan pengetahuan yang dihindari kebanyakan orang.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Occultist** |
| **Class ID Database** | `CID: 20` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Apprentice` |
| **Promosi Lanjutan** | `Cultist` |
| **Peran Utama** | `Dark Hexer & Siphon Caster` |
| **Pertumbuhan Stat Alami** | `+2 INT, +1 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **2** | **17** | **7** | **11** | **5** | **6** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +1 LUK`
* **Kurva EXP Kelas:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `150` | `Base 50 + (VIT 6 * 15) + (STR 2 * 5)` |
| **Max MP** | `156` | `Base 20 + (INT 17 * 8)` |
| **Max SP** | `54` | `Base 20 + (VIT 6 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `5` | `(STR 2 * 2) + (DEX 7 * 0.5)` |
| **DEF** | `15` | `Base 5 + (VIT 6 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `36` | `Base 2 + (INT 17 * 2)` |
| **MDF** | `29` | `Base 5 + (INT 17 * 1.2) + (VIT 6 * 0.8)` |
| **Action Speed** | `12` | `Base 5 + (AGI 5 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.4%` | `85% + (DEX 7 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.5%` | `2% + (AGI 5 * 0.2%) + (LUK 11 * 0.05%)` |
| **Critical Rate (CRI)** | `5.5%` | `3% + (DEX 7 * 0.2%) + (LUK 11 * 0.1%)` |
| **Critical Evasion (CEV)** | `2.2%` | `(LUK 11 * 0.15%) + (VIT 6 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.0%` | `150% + (STR 2 * 0.3%) + (DEX 7 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.0%` | `100% + (VIT 6 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.18%` | `VIT 6 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.51%` | `INT 17 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.32%` | `3% + (AGI 5 * 0.04%) + (VIT 6 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Hex of Agony** | `P1: Single Target Finisher` | `Black Magic` / `Dark` | `12 MP` | 1 Musuh | `a.mat * 1.5 - b.mdf * 0.3` | Curse (100%) | 📜 `Scroll: Hex of Agony` (`#530`) | Kutukan rasa sakit -> Mengakibatkan Curse (Anti-Heal). |
| **Lv 5** | **Blood Tap** | `P2: Utility / Buff / Stance` | `Black Magic` / `None` | `10% HP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Blood Tap` (`#531`) | Mengorbankan 10% HP -> Memulihkan 30% Max MP. |
| **Lv 10** | **Dark Orb** | `P3: Multi-Target AoE` | `Black Magic` / `Dark` | `14 MP` | 1 Musuh | `a.mat * 2.0 - b.mdf * 0.3` | - | 📜 `Scroll: Dark Orb` (`#532`) | Bola energi kegelapan menguras batin target. |
| **Lv 18** | **Siphon Life** | `P4: Breaker / Status Infliction` | `Black Magic` / `Dark` | `18 MP` | 1 Musuh | `a.mat * 1.8 - b.mdf * 0.3` | - | 📜 `Scroll: Siphon Life` (`#533`) | Menghisap darah musuh: Memulihkan 50% damage dealt. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Apprentice ["Apprentice"] --> Current ["Occultist (T2)"]
    Current --> Next_Cultist ["Cultist"]
```
