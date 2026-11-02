---
title: Brahma
class_id: 15
tier: 5
branch: Jalur Fisik (Melee / Tank)
level_cap: 60
primary_role: Supreme Chi Incarnate & Meridian Annihilator
tags:
  - Class_Database
  - Tier_5
  - Fisik
---

# 🛡️ Database Kelas: Brahma
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Mahaguru bela diri yang telah menempuh disiplin tertinggi hingga tenaga batinnya mampu menandingi kekuatan senjata.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Brahma** |
| **Class ID Database** | `CID: 15` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Monk` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Supreme Chi Incarnate & Meridian Annihilator` |
| **Pertumbuhan Stat Alami** | `+3 AGI, +1 STR, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **48** | **18** | **30** | **18** | **60** | **36** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 AGI, +1 STR, +1 DEX`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `830` | `Base 50 + (VIT 36 * 15) + (STR 48 * 5)` |
| **Max MP** | `164` | `Base 20 + (INT 18 * 8)` |
| **Max SP** | `296` | `Base 20 + (VIT 36 * 5) + (STR 48 * 2)` *(Preserved antar battle)* |
| **ATK** | `111` | `(STR 48 * 2) + (DEX 30 * 0.5)` |
| **DEF** | `83` | `Base 5 + (VIT 36 * 1.5) + (STR 48 * 0.5)` |
| **MAT** | `38` | `Base 2 + (INT 18 * 2)` |
| **MDF** | `54` | `Base 5 + (INT 18 * 1.2) + (VIT 36 * 0.8)` |
| **Action Speed** | `95` | `Base 5 + (AGI 60 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `91.0%` | `85% + (DEX 30 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `14.9%` | `2% + (AGI 60 * 0.2%) + (LUK 18 * 0.05%)` |
| **Critical Rate (CRI)** | `10.8%` | `3% + (DEX 30 * 0.2%) + (LUK 18 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.3%` | `(LUK 18 * 0.15%) + (VIT 36 * 0.1%)` |
| **Critical Damage (CDMG)** | `170.4%` | `150% + (STR 48 * 0.3%) + (DEX 30 * 0.2%)` |
| **Guard Efficiency (GRD)** | `118.0%` | `100% + (VIT 36 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.08%` | `VIT 36 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.54%` | `INT 18 * 0.03%` |
| **SP Regen / Turn (TRG)** | `6.12%` | `3% + (AGI 60 * 0.04%) + (VIT 36 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Spear`, `Gloves`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **108 Lotus Strikes** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `50 SP` | 1 Musuh | `(a.atk * 0.6 - b.def * 0.05) * 8` | - | ⭐ **Eksklusif (Ultimate)** | 8 pukulan teratai suci garansi Critical. |
| **Lv 50** | **State of Nirvana** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `40 SP` | Diri Sendiri | *Non-Damage / Buff* | - | ⭐ **Eksklusif (Ultimate)** | Kondisi nirwana: Memulihkan 100% SP + Kebal semua status (3 turn). |
| **Lv 52** | **Asura Wrath Wave** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `46 SP` | Semua Musuh | `a.atk * 3.2 - b.def * 0.15` | - | 📜 `Scroll: Asura Wrath Wave` (`#456`) | Ledakan hawa murni membabat seluruh musuh. |
| **Lv 55** | **Meridian Annihilation** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `48 SP` | 1 Musuh | `a.atk * 3.8 - b.def * 0.05` | Stun (100%) | 📜 `Scroll: Meridian Annihilation` (`#457`) | Menghancurkan seluruh titik cakra lawan -> Mengakibatkan Stun. |
| **Lv 60** | **Supreme Chi Void** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `60 SP` | 1 Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Pukulan kehampaan absolut Brahma melenyapkan eksistensi. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Monk ["Monk"] --> Current ["Brahma (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
