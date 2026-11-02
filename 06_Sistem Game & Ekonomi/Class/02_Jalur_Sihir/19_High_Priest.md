---
title: High Priest
class_id: 35
tier: 5
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 60
primary_role: Supreme Miracle & Divine Rebirth High Priest
tags:
  - Class_Database
  - Tier_5
  - Sihir
---

# 🛡️ Database Kelas: High Priest
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Pemuka suci yang dihormati karena kedalaman iman, kekuatan mukjizat, dan pengaruhnya di kalangan umat.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **High Priest** |
| **Class ID Database** | `CID: 35` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Priest` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Supreme Miracle & Divine Rebirth High Priest` |
| **Pertumbuhan Stat Alami** | `+3 INT, +2 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **12** | **70** | **20** | **25** | **18** | **45** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 INT, +2 VIT`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `785` | `Base 50 + (VIT 45 * 15) + (STR 12 * 5)` |
| **Max MP** | `580` | `Base 20 + (INT 70 * 8)` |
| **Max SP** | `269` | `Base 20 + (VIT 45 * 5) + (STR 12 * 2)` *(Preserved antar battle)* |
| **ATK** | `22` | `(STR 12 * 2) + (DEX 20 * 0.5)` |
| **DEF** | `78` | `Base 5 + (VIT 45 * 1.5) + (STR 12 * 0.5)` |
| **MAT** | `142` | `Base 2 + (INT 70 * 2)` |
| **MDF** | `125` | `Base 5 + (INT 70 * 1.2) + (VIT 45 * 0.8)` |
| **Action Speed** | `32` | `Base 5 + (AGI 18 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.0%` | `85% + (DEX 20 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `6.8%` | `2% + (AGI 18 * 0.2%) + (LUK 25 * 0.05%)` |
| **Critical Rate (CRI)** | `9.5%` | `3% + (DEX 20 * 0.2%) + (LUK 25 * 0.1%)` |
| **Critical Evasion (CEV)** | `8.2%` | `(LUK 25 * 0.15%) + (VIT 45 * 0.1%)` |
| **Critical Damage (CDMG)** | `157.6%` | `150% + (STR 12 * 0.3%) + (DEX 20 * 0.2%)` |
| **Guard Efficiency (GRD)** | `122.5%` | `100% + (VIT 45 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.35%` | `VIT 45 * 0.03%` |
| **MP Regen / Turn (MRG)** | `2.10%` | `INT 70 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.62%` | `3% + (AGI 18 * 0.04%) + (VIT 45 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 48** | **Divine Miracle Shower** | `P1: Single Target Finisher` | `White Magic` / `Holy` | `55 MP` | Semua Kawan | `a.mat * 4.0 + 350` | - | 📜 `Scroll: Divine Miracle Shower` (`#523`) | Hujan mukjizat menyembuhkan seluruh party secara masif. |
| **Lv 50** | **Grace of Sang Hyang** | `P2: Utility / Buff / Stance` | `White Magic` / `Holy` | `60 MP` | 1 Kawan | `a.mat * 8.0 + 800` | - | 📜 `Scroll: Grace of Sang Hyang` (`#524`) | Rahmat tertinggi Sang Hyang memulihkan jiwa dan raga. |
| **Lv 52** | **Divine Exorcism** | `P3: Multi-Target AoE` | `White Magic` / `Holy` | `45 MP` | 1 Musuh | `a.mat * 4.5 - b.mdf * 0.1` | - | 📜 `Scroll: Divine Exorcism` (`#525`) | Pengusiran roh jahat berdaya serang suci mutlak. |
| **Lv 55** | **Mass Resurrection** | `P4: Breaker / Status Infliction` | `White Magic` / `None` | `80 MP` | Semua Kawan | *Non-Damage / Buff* | - | ⭐ **Eksklusif (Ultimate)** | Membangkitkan seluruh kawan yang gugur di medan laga. |
| **Lv 60** | **Miracle of Rebirth** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Holy` | `90 MP` | Semua Kawan | `a.mat * 5.0 + 500` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Full Party Revive + Full HP Recovery. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Priest ["Priest"] --> Current ["High Priest (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
