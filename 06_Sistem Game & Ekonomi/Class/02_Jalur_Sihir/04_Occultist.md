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
| **Pertumbuhan Stat Alami** | `+1.0 INT, +1.0 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **1** | **5** | **3** | **5** | **2** | **2** |
| **Grade Evaluasi** | **Grade E** | **Grade C** | **Grade D** | **Grade C** | **Grade D** | **Grade D** |
| **Growth Rate Alami** | `+0.2/Lv` | `+1.0/Lv` | `+0.6/Lv` | `+1.0/Lv` | `+0.4/Lv` | `+0.4/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.0 INT, +1.0 LUK`
* **Kurva EXP & Batas Level:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `85` | `Base 50 + (VIT 2 * 15) + (STR 1 * 5)` |
| **Max MP** | `60` | `Base 20 + (INT 5 * 8)` |
| **Max SP** | `32` | `Base 20 + (VIT 2 * 5) + (STR 1 * 2)` *(Preserved antar battle)* |
| **ATK** | `2` | `(STR 1 * 2) + (DEX 3 * 0.5)` |
| **DEF** | `8` | `Base 5 + (VIT 2 * 1.5) + (STR 1 * 0.5)` |
| **MAT** | `12` | `Base 2 + (INT 5 * 2)` |
| **MDF** | `12` | `Base 5 + (INT 5 * 1.2) + (VIT 2 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.6%` | `85% + (DEX 3 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.6%` | `2% + (AGI 2 * 0.2%) + (LUK 5 * 0.05%)` |
| **Critical Rate (CRI)** | `4.1%` | `3% + (DEX 3 * 0.2%) + (LUK 5 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 5 * 0.15%) + (VIT 2 * 0.1%)` |
| **Critical Damage (CDMG)** | `150.9%` | `150% + (STR 1 * 0.3%) + (DEX 3 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.0%` | `100% + (VIT 2 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.06%` | `VIT 2 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.15%` | `INT 5 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.12%` | `3% + (AGI 2 * 0.04%) + (VIT 2 * 0.02%)` |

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
