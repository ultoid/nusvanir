---
title: Chronomancer
class_id: 49
tier: 6
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 70
primary_role: Time Distortion & Chronos Apocalypse Master
tags:
  - Class_Database
  - Tier_6
  - Sihir
---

# 🛡️ Database Kelas: Chronomancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 6` | **Batas Level:** `Lv. 1 – 70`

Penyihir langka yang mempelajari aliran waktu dan berani mengutak-atik urutan peristiwa yang seharusnya tidak disentuh.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Chronomancer** |
| **Class ID Database** | `CID: 49` |
| **Tier Penguasaan** | `Tier 6` *(Level Cap: Lv. 70)* |
| **Promosi Dari** | `Archmage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Time Distortion & Chronos Apocalypse Master` |
| **Pertumbuhan Stat Alami** | `+4 INT, +2 AGI, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **15** | **88** | **38** | **25** | **45** | **30** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+4 INT, +2 AGI, +1 DEX`
* **Kurva EXP Kelas:** `Tier 6` *(Batas Maksimum: Lv. 70)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `575` | `Base 50 + (VIT 30 * 15) + (STR 15 * 5)` |
| **Max MP** | `724` | `Base 20 + (INT 88 * 8)` |
| **Max SP** | `200` | `Base 20 + (VIT 30 * 5) + (STR 15 * 2)` *(Preserved antar battle)* |
| **ATK** | `34` | `(STR 15 * 2) + (DEX 38 * 0.5)` |
| **DEF** | `57` | `Base 5 + (VIT 30 * 1.5) + (STR 15 * 0.5)` |
| **MAT** | `178` | `Base 2 + (INT 88 * 2)` |
| **MDF** | `134` | `Base 5 + (INT 88 * 1.2) + (VIT 30 * 0.8)` |
| **Action Speed** | `72` | `Base 5 + (AGI 45 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `92.6%` | `85% + (DEX 38 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `12.2%` | `2% + (AGI 45 * 0.2%) + (LUK 25 * 0.05%)` |
| **Critical Rate (CRI)** | `13.1%` | `3% + (DEX 38 * 0.2%) + (LUK 25 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.8%` | `(LUK 25 * 0.15%) + (VIT 30 * 0.1%)` |
| **Critical Damage (CDMG)** | `162.1%` | `150% + (STR 15 * 0.3%) + (DEX 38 * 0.2%)` |
| **Guard Efficiency (GRD)** | `115.0%` | `100% + (VIT 30 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.90%` | `VIT 30 * 0.03%` |
| **MP Regen / Turn (MRG)** | `2.64%` | `INT 88 * 0.03%` |
| **SP Regen / Turn (TRG)** | `5.40%` | `3% + (AGI 45 * 0.04%) + (VIT 30 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 60** | **Temporal Distortion** | `P1: Single Target Finisher` | `Black Magic` / `Neutral` | `55 MP` | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Slow (100%) | ⭐ **Eksklusif (Ultimate)** | Distorsi ruang waktu menunda giliran seluruh lawan -> Slow. |
| **Lv 62** | **Grand Haste** | `P2: Utility / Buff / Stance` | `Black Magic` / `None` | `50 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Grand Haste` (`#507`) | Mempercepat waktu party: AGI +50% selama 3 turn. |
| **Lv 65** | **Rewind Fate** | `P3: Multi-Target AoE` | `White Magic` / `None` | `70 MP` | Semua Kawan | `a.mat * 3.0 + 300` | - | 📜 `Scroll: Rewind Fate` (`#508`) | Memutar balik waktu: Memulihkan HP party ke kondisi semula. |
| **Lv 70** | **Chronos Apocalypse: Time Stop** | `P4: Breaker / Status Infliction` | `Ultimate` / `Neutral` | `95 MP` | Semua Musuh | `a.mat * 6.0 - b.mdf * 0.05` | Stun (100%) | ⭐ **Eksklusif (Ultimate)** | Ultimate: Menghentikan waktu total, musuh kehilangan giliran mutlak. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Archmage ["Archmage"] --> Current ["Chronomancer (T6)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
