---
title: Warlock
class_id: 36
tier: 5
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 60
primary_role: Netherworld Void Singularity Warlock
tags:
  - Class_Database
  - Tier_5
  - Sihir
---

# 🛡️ Database Kelas: Warlock
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Penyihir yang memperoleh kekuatan melalui perjanjian dan sumber gaib yang menuntut harga lebih besar daripada sihir biasa.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Warlock** |
| **Class ID Database** | `CID: 36` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Necromancer` |
| **Promosi Lanjutan** | `Void Incarnate` |
| **Peran Utama** | `Netherworld Void Singularity Warlock` |
| **Pertumbuhan Stat Alami** | `+3 INT, +2 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **12** | **72** | **25** | **38** | **20** | **28** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 INT, +2 LUK`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `530` | `Base 50 + (VIT 28 * 15) + (STR 12 * 5)` |
| **Max MP** | `596` | `Base 20 + (INT 72 * 8)` |
| **Max SP** | `184` | `Base 20 + (VIT 28 * 5) + (STR 12 * 2)` *(Preserved antar battle)* |
| **ATK** | `24` | `(STR 12 * 2) + (DEX 25 * 0.5)` |
| **DEF** | `53` | `Base 5 + (VIT 28 * 1.5) + (STR 12 * 0.5)` |
| **MAT** | `146` | `Base 2 + (INT 72 * 2)` |
| **MDF** | `113` | `Base 5 + (INT 72 * 1.2) + (VIT 28 * 0.8)` |
| **Action Speed** | `35` | `Base 5 + (AGI 20 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `90.0%` | `85% + (DEX 25 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `7.9%` | `2% + (AGI 20 * 0.2%) + (LUK 38 * 0.05%)` |
| **Critical Rate (CRI)** | `11.8%` | `3% + (DEX 25 * 0.2%) + (LUK 38 * 0.1%)` |
| **Critical Evasion (CEV)** | `8.5%` | `(LUK 38 * 0.15%) + (VIT 28 * 0.1%)` |
| **Critical Damage (CDMG)** | `158.6%` | `150% + (STR 12 * 0.3%) + (DEX 25 * 0.2%)` |
| **Guard Efficiency (GRD)** | `114.0%` | `100% + (VIT 28 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.84%` | `VIT 28 * 0.03%` |
| **MP Regen / Turn (MRG)** | `2.16%` | `INT 72 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.36%` | `3% + (AGI 20 * 0.04%) + (VIT 28 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 45** | **Curse of the Void** | `P1: Single Target Finisher` | `Black Magic` / `Dark` | `48 MP` | Semua Musuh | `a.mat * 2.8 - b.mdf * 0.1` | Curse (100%) | ⭐ **Eksklusif (Ultimate)** | Kutukan kehampaan -> Mengakibatkan Curse & Vulnerable. |
| **Lv 50** | **Void Singularity** | `P2: Utility / Buff / Stance` | `Black Magic` / `Dark` | `65 MP` | Semua Musuh | `a.mat * 4.2 - b.mdf * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Singularitas lubang hitam menyedot seluruh HP musuh. |
| **Lv 52** | **Avatar of Demon Lord** | `P3: Multi-Target AoE` | `Summon` / `Dark` | `60 MP, 25% HP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Avatar of Demon Lord` (`#542`) | Korbankan 25% HP menjelma wujud penguasa neraka. |
| **Lv 55** | **Netherworld Grasp** | `P4: Breaker / Status Infliction` | `Black Magic` / `Dark` | `55 MP` | 1 Musuh | `a.mat * 4.0 - b.mdf * 0.05` | - | 📜 `Scroll: Netherworld Grasp` (`#543`) | Cengkeraman neraka menguras 80% HP musuh menjadi darah user. |
| **Lv 60** | **Calamity of the Netherworld** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Dark` | `85 MP` | Semua Musuh | `a.mat * 5.6 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Gerbang alam baka terbuka menelan seisi medan pertempuran. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Necromancer ["Necromancer"] --> Current ["Warlock (T5)"]
    Current --> Next_Void_Incarnate ["Void Incarnate"]
```
