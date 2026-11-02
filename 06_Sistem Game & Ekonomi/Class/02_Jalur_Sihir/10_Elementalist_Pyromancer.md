---
title: Elementalist - Pyromancer
class_id: 24
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Fire Burst & Burn Specialist
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Pyromancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir unsur api yang membentuk bara, panas, dan ledakan menjadi senjata di medan pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Pyromancer** |
| **Class ID Database** | `CID: 24` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Fire Burst & Burn Specialist` |
| **Pertumbuhan Stat Alami** | `+3 INT, +1 DEX, +1 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **8** | **60** | **25** | **15** | **22** | **25** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 INT, +1 DEX, +1 VIT`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `465` | `Base 50 + (VIT 25 * 15) + (STR 8 * 5)` |
| **Max MP** | `500` | `Base 20 + (INT 60 * 8)` |
| **Max SP** | `161` | `Base 20 + (VIT 25 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `20` | `(STR 8 * 2) + (DEX 25 * 0.5)` |
| **DEF** | `46` | `Base 5 + (VIT 25 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `122` | `Base 2 + (INT 60 * 2)` |
| **MDF** | `97` | `Base 5 + (INT 60 * 1.2) + (VIT 25 * 0.8)` |
| **Action Speed** | `38` | `Base 5 + (AGI 22 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `90.0%` | `85% + (DEX 25 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `7.2%` | `2% + (AGI 22 * 0.2%) + (LUK 15 * 0.05%)` |
| **Critical Rate (CRI)** | `9.5%` | `3% + (DEX 25 * 0.2%) + (LUK 15 * 0.1%)` |
| **Critical Evasion (CEV)** | `4.8%` | `(LUK 15 * 0.15%) + (VIT 25 * 0.1%)` |
| **Critical Damage (CDMG)** | `157.4%` | `150% + (STR 8 * 0.3%) + (DEX 25 * 0.2%)` |
| **Guard Efficiency (GRD)** | `112.5%` | `100% + (VIT 25 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.75%` | `VIT 25 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.80%` | `INT 60 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.38%` | `3% + (AGI 22 * 0.04%) + (VIT 25 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 40** | **Inferno Pillar** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `45 MP` | Semua Musuh | `a.mat * 2.8 - b.mdf * 0.2` | Burn (100%) | 📜 `Scroll: Inferno Pillar` (`#470`) | Pilar api neraka membakar semua musuh -> Mengakibatkan Burn. |
| **Lv 42** | **Scorching Wave** | `P2: Utility / Buff / Stance` | `Black Magic` / `Fire` | `35 MP` | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | - | 📜 `Scroll: Scorching Wave` (`#471`) | Gelombang panas menyengat langsung membakar titik vital. |
| **Lv 45** | **Flame Shield** | `P3: Multi-Target AoE` | `Black Magic` / `Fire` | `30 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Flame Shield` (`#472`) | Perisai api: Melindungi diri + Membakar musuh yang memukul. |
| **Lv 48** | **Hellfire Flare** | `P4: Breaker / Status Infliction` | `Black Magic` / `Fire` | `55 MP` | 1 Musuh | `a.mat * 4.2 - b.mdf * 0.1` | - | 📜 `Scroll: Hellfire Flare` (`#473`) | Kobaran api neraka terdalam dengan daya musnah absolut. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Pyromancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
