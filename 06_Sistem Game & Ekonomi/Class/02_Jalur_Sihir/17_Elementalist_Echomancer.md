---
title: Elementalist - Echomancer
class_id: 31
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Sonic Vibration & Silence Disruption Caster
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Echomancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir gema yang menjadikan suara, resonansi, dan getaran sebagai medium untuk sihir yang tidak biasa.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Echomancer** |
| **Class ID Database** | `CID: 31` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Sonic Vibration & Silence Disruption Caster` |
| **Pertumbuhan Stat Alami** | `+3 INT, +1 DEX, +1 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **8** | **58** | **28** | **18** | **26** | **22** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 INT, +1 DEX, +1 AGI`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `420` | `Base 50 + (VIT 22 * 15) + (STR 8 * 5)` |
| **Max MP** | `484` | `Base 20 + (INT 58 * 8)` |
| **Max SP** | `146` | `Base 20 + (VIT 22 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `22` | `(STR 8 * 2) + (DEX 28 * 0.5)` |
| **DEF** | `42` | `Base 5 + (VIT 22 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `118` | `Base 2 + (INT 58 * 2)` |
| **MDF** | `91` | `Base 5 + (INT 58 * 1.2) + (VIT 22 * 0.8)` |
| **Action Speed** | `44` | `Base 5 + (AGI 26 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `90.6%` | `85% + (DEX 28 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `8.1%` | `2% + (AGI 26 * 0.2%) + (LUK 18 * 0.05%)` |
| **Critical Rate (CRI)** | `10.4%` | `3% + (DEX 28 * 0.2%) + (LUK 18 * 0.1%)` |
| **Critical Evasion (CEV)** | `4.9%` | `(LUK 18 * 0.15%) + (VIT 22 * 0.1%)` |
| **Critical Damage (CDMG)** | `158.0%` | `150% + (STR 8 * 0.3%) + (DEX 28 * 0.2%)` |
| **Guard Efficiency (GRD)** | `111.0%` | `100% + (VIT 22 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.66%` | `VIT 22 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.74%` | `INT 58 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.48%` | `3% + (AGI 26 * 0.04%) + (VIT 22 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 40** | **Ultrasonic Pulse** | `P1: Single Target Finisher` | `Black Magic` / `Sound` | `40 MP` | Semua Musuh | `a.mat * 2.5 - b.mdf * 0.2` | Silence (100%) | 📜 `Scroll: Ultrasonic Pulse` (`#498`) | Gelombang ultrasonik memekakkan telinga -> Silence. |
| **Lv 42** | **Sonic Screech** | `P2: Utility / Buff / Stance` | `Black Magic` / `Sound` | `32 MP` | 1 Musuh | `a.mat * 3.0 - b.mdf * 0.1` | Confuse (100%) | 📜 `Scroll: Sonic Screech` (`#499`) | Jeritan sonik menusuk gendang telinga -> Confuse. |
| **Lv 45** | **Infrasonic Mute** | `P3: Multi-Target AoE` | `Black Magic` / `Sound` | `28 MP` | 1 Musuh | *Non-Damage / Buff* | Silence (100%) | 📜 `Scroll: Infrasonic Mute` (`#500`) | Getaran infrasonik mematikan mantra -> Mengakibatkan Silence. |
| **Lv 48** | **Vibrational Burst** | `P4: Breaker / Status Infliction` | `Black Magic` / `Sound` | `55 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Vibrational Burst` (`#501`) | Ledakan resonansi getaran memecahkan organ dalam lawan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Echomancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
