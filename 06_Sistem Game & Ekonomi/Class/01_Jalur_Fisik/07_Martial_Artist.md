---
title: Martial Artist
class_id: 7
tier: 3
branch: Jalur Fisik (Melee / Tank)
level_cap: 40
primary_role: Chi Master & Fast Evasion Striker
tags:
  - Class_Database
  - Tier_3
  - Fisik
---

# 🛡️ Database Kelas: Martial Artist
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 3` | **Batas Level:** `Lv. 1 – 40`

Pendekar yang mengasah tubuh dan teknik melalui disiplin panjang hingga setiap geraknya menjadi senjata.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Martial Artist** |
| **Class ID Database** | `CID: 7` |
| **Tier Penguasaan** | `Tier 3` *(Level Cap: Lv. 40)* |
| **Promosi Dari** | `Brawler` |
| **Promosi Lanjutan** | `Monk` |
| **Peran Utama** | `Chi Master & Fast Evasion Striker` |
| **Pertumbuhan Stat Alami** | `+2 AGI, +1 STR, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **26** | **5** | **18** | **10** | **28** | **16** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 AGI, +1 STR, +1 DEX`
* **Kurva EXP Kelas:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `420` | `Base 50 + (VIT 16 * 15) + (STR 26 * 5)` |
| **Max MP** | `60` | `Base 20 + (INT 5 * 8)` |
| **Max SP** | `152` | `Base 20 + (VIT 16 * 5) + (STR 26 * 2)` *(Preserved antar battle)* |
| **ATK** | `61` | `(STR 26 * 2) + (DEX 18 * 0.5)` |
| **DEF** | `42` | `Base 5 + (VIT 16 * 1.5) + (STR 26 * 0.5)` |
| **MAT** | `12` | `Base 2 + (INT 5 * 2)` |
| **MDF** | `23` | `Base 5 + (INT 5 * 1.2) + (VIT 16 * 0.8)` |
| **Action Speed** | `47` | `Base 5 + (AGI 28 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `88.6%` | `85% + (DEX 18 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `8.1%` | `2% + (AGI 28 * 0.2%) + (LUK 10 * 0.05%)` |
| **Critical Rate (CRI)** | `7.6%` | `3% + (DEX 18 * 0.2%) + (LUK 10 * 0.1%)` |
| **Critical Evasion (CEV)** | `3.1%` | `(LUK 10 * 0.15%) + (VIT 16 * 0.1%)` |
| **Critical Damage (CDMG)** | `161.4%` | `150% + (STR 26 * 0.3%) + (DEX 18 * 0.2%)` |
| **Guard Efficiency (GRD)** | `108.0%` | `100% + (VIT 16 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.48%` | `VIT 16 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.15%` | `INT 5 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.44%` | `3% + (AGI 28 * 0.04%) + (VIT 16 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Gloves`, `Spear`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 20** | **Whirlwind Rush** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `26 SP` | 1 Musuh | `(a.atk * 0.65 - b.def * 0.1) * 4` | - | 📜 `Scroll: Whirlwind Rush` (`#448`) | 4 kombinasi pukulan dan tendangan kilat. |
| **Lv 22** | **Dragon Stance** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `22 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Stance` (`#449`) | Kuda-kuda naga: ATK +25%, AGI +20%, Counter Rate +30%. |
| **Lv 25** | **Chi Shockwave** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `24 SP` | Semua Musuh | `a.atk * 1.6 - b.def * 0.2` | - | 📜 `Scroll: Chi Shockwave` (`#450`) | Gelombang chi melingkar menyapu seluruh musuh. |
| **Lv 28** | **Meridian Lock** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `28 SP` | 1 Musuh | `a.atk * 2.0 - b.def * 0.2` | Paralyze (100%) | 📜 `Scroll: Meridian Lock` (`#451`) | Mengunci aliran darah -> Mengakibatkan Paralyze pasti. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Brawler ["Brawler"] --> Current ["Martial Artist (T3)"]
    Current --> Next_Monk ["Monk"]
```
