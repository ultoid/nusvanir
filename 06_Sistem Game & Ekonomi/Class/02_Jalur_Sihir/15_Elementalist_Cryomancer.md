---
title: Elementalist - Cryomancer
class_id: 29
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Ice Freeze & CC Specialist Caster
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Cryomancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir unsur es yang mengendalikan dingin, embun beku, dan kristal untuk melemahkan atau membekukan lawan.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Cryomancer** |
| **Class ID Database** | `CID: 29` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Ice Freeze & CC Specialist Caster` |
| **Pertumbuhan Stat Alami** | `+3 INT, +1 VIT, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **8** | **56** | **22** | **16** | **20** | **32** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 INT, +1 VIT, +1 DEX`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `570` | `Base 50 + (VIT 32 * 15) + (STR 8 * 5)` |
| **Max MP** | `468` | `Base 20 + (INT 56 * 8)` |
| **Max SP** | `196` | `Base 20 + (VIT 32 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `19` | `(STR 8 * 2) + (DEX 22 * 0.5)` |
| **DEF** | `57` | `Base 5 + (VIT 32 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `114` | `Base 2 + (INT 56 * 2)` |
| **MDF** | `97` | `Base 5 + (INT 56 * 1.2) + (VIT 32 * 0.8)` |
| **Action Speed** | `35` | `Base 5 + (AGI 20 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.4%` | `85% + (DEX 22 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `6.8%` | `2% + (AGI 20 * 0.2%) + (LUK 16 * 0.05%)` |
| **Critical Rate (CRI)** | `9.0%` | `3% + (DEX 22 * 0.2%) + (LUK 16 * 0.1%)` |
| **Critical Evasion (CEV)** | `5.6%` | `(LUK 16 * 0.15%) + (VIT 32 * 0.1%)` |
| **Critical Damage (CDMG)** | `156.8%` | `150% + (STR 8 * 0.3%) + (DEX 22 * 0.2%)` |
| **Guard Efficiency (GRD)** | `116.0%` | `100% + (VIT 32 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.96%` | `VIT 32 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.68%` | `INT 56 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.44%` | `3% + (AGI 20 * 0.04%) + (VIT 32 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 40** | **Blizzard Tempest** | `P1: Single Target Finisher` | `Black Magic` / `Ice` | `45 MP` | Semua Musuh | `a.mat * 2.6 - b.mdf * 0.2` | Freeze (100%) | 📜 `Scroll: Blizzard Tempest` (`#490`) | Badai salju area -> Mengakibatkan Slow & Freeze. |
| **Lv 42** | **Frost Armor** | `P2: Utility / Buff / Stance` | `Black Magic` / `Ice` | `30 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Frost Armor` (`#491`) | Zirah es kristal: DEF/MDF +30% + Membekukan penyerang. |
| **Lv 45** | **Ice Mirror** | `P3: Multi-Target AoE` | `Black Magic` / `Ice` | `32 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Ice Mirror` (`#492`) | Cermin es: Memantulkan 35% sihir musuh kembali ke pemantul. |
| **Lv 48** | **Glacial Cataclysm** | `P4: Breaker / Status Infliction` | `Black Magic` / `Ice` | `55 MP` | Semua Musuh | `a.mat * 3.9 - b.mdf * 0.1` | - | 📜 `Scroll: Glacial Cataclysm` (`#493`) | Bencana gletser purba membekukan seisi ruangan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Cryomancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
