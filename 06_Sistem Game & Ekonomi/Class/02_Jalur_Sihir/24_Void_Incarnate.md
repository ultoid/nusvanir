---
title: Void Incarnate
class_id: 50
tier: 6
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 70
primary_role: Void Incarnate & Absolute Matter Annihilator
tags:
  - Class_Database
  - Tier_6
  - Sihir
---

# 🛡️ Database Kelas: Void Incarnate
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 6` | **Batas Level:** `Lv. 1 – 70`

Sosok yang telah menyatu dengan kekuatan Void, menjadi keberadaan asing yang sulit lagi disebut sepenuhnya fana.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Void Incarnate** |
| **Class ID Database** | `CID: 50` |
| **Tier Penguasaan** | `Tier 6` *(Level Cap: Lv. 70)* |
| **Promosi Dari** | `Warlock` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Void Incarnate & Absolute Matter Annihilator` |
| **Pertumbuhan Stat Alami** | `+4 INT, +2 LUK, +1 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **20** | **90** | **32** | **45** | **28** | **42** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+4 INT, +2 LUK, +1 VIT`
* **Kurva EXP Kelas:** `Tier 6` *(Batas Maksimum: Lv. 70)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `780` | `Base 50 + (VIT 42 * 15) + (STR 20 * 5)` |
| **Max MP** | `740` | `Base 20 + (INT 90 * 8)` |
| **Max SP** | `270` | `Base 20 + (VIT 42 * 5) + (STR 20 * 2)` *(Preserved antar battle)* |
| **ATK** | `36` | `(STR 20 * 2) + (DEX 32 * 0.5)` |
| **DEF** | `78` | `Base 5 + (VIT 42 * 1.5) + (STR 20 * 0.5)` |
| **MAT** | `182` | `Base 2 + (INT 90 * 2)` |
| **MDF** | `146` | `Base 5 + (INT 90 * 1.2) + (VIT 42 * 0.8)` |
| **Action Speed** | `47` | `Base 5 + (AGI 28 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `91.4%` | `85% + (DEX 32 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `9.9%` | `2% + (AGI 28 * 0.2%) + (LUK 45 * 0.05%)` |
| **Critical Rate (CRI)** | `13.9%` | `3% + (DEX 32 * 0.2%) + (LUK 45 * 0.1%)` |
| **Critical Evasion (CEV)** | `10.9%` | `(LUK 45 * 0.15%) + (VIT 42 * 0.1%)` |
| **Critical Damage (CDMG)** | `162.4%` | `150% + (STR 20 * 0.3%) + (DEX 32 * 0.2%)` |
| **Guard Efficiency (GRD)** | `121.0%` | `100% + (VIT 42 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.26%` | `VIT 42 * 0.03%` |
| **MP Regen / Turn (MRG)** | `2.70%` | `INT 90 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.96%` | `3% + (AGI 28 * 0.04%) + (VIT 42 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Rune`, `Staff`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 60** | **Event Horizon** | `P1: Single Target Finisher` | `Black Magic` / `Dark` | `65 MP` | Semua Musuh | `a.mat * 4.0 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Cakrawala peristiwa: Mengabaikan 50% MDF seluruh musuh. |
| **Lv 62** | **Nihility Rupture** | `P2: Utility / Buff / Stance` | `Black Magic` / `Dark` | `70 MP` | 1 Musuh | `a.mat * 4.8 - b.mdf * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Sobekan kehampaan kosmik mengabaikan 100% MDF lawan. |
| **Lv 65** | **Black Hole Collapse** | `P3: Multi-Target AoE` | `Black Magic` / `Dark` | `80 MP` | Semua Musuh | `a.mat * 4.5 - b.mdf * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Runtuhnya lubang hitam menelan seluruh musuh. |
| **Lv 70** | **Void Annihilation: Absolute Zero Matter** | `P4: Breaker / Status Infliction` | `Ultimate` / `Dark` | `95 MP` | Semua Musuh | `a.mat * 6.5` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Lenyapnya segala materi dan eksistensi di hadapan ketiadaan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Warlock ["Warlock"] --> Current ["Void Incarnate (T6)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
