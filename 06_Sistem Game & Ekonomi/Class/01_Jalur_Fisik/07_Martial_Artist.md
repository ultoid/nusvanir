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
| **Pertumbuhan Stat Alami** | `+1.4 AGI, +1.4 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **7** | **2** | **4** | **2** | **7** | **4** |
| **Grade Evaluasi** | **Grade B** | **Grade D** | **Grade C** | **Grade D** | **Grade B** | **Grade C** |
| **Growth Rate Alami** | `+1.4/Lv` | `+0.4/Lv` | `+0.8/Lv` | `+0.4/Lv` | `+1.4/Lv` | `+0.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.4 AGI, +1.4 STR`
* **Kurva EXP & Batas Level:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `145` | `Base 50 + (VIT 4 * 15) + (STR 7 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `54` | `Base 20 + (VIT 4 * 5) + (STR 7 * 2)` *(Preserved antar battle)* |
| **ATK** | `16` | `(STR 7 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `14` | `Base 5 + (VIT 4 * 1.5) + (STR 7 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `10` | `Base 5 + (INT 2 * 1.2) + (VIT 4 * 0.8)` |
| **Action Speed** | `15` | `Base 5 + (AGI 7 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.5%` | `2% + (AGI 7 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `4.0%` | `3% + (DEX 4 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.7%` | `(LUK 2 * 0.15%) + (VIT 4 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.9%` | `150% + (STR 7 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.0%` | `100% + (VIT 4 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.12%` | `VIT 4 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.36%` | `3% + (AGI 7 * 0.04%) + (VIT 4 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Gloves`, `Spear`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Whirlwind Rush** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `26 SP` | 1 Musuh | `(a.atk * 0.65 - b.def * 0.1) * 4` | - | 📜 `Scroll: Whirlwind Rush` (`#448`) | 4 kombinasi pukulan dan tendangan kilat. |
| **Lv 6** | **Dragon Stance** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `22 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Stance` (`#449`) | Kuda-kuda naga: ATK +25%, AGI +20%, Counter Rate +30%. |
| **Lv 12** | **Chi Shockwave** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `24 SP` | Semua Musuh | `a.atk * 1.6 - b.def * 0.2` | - | 📜 `Scroll: Chi Shockwave` (`#450`) | Gelombang chi melingkar menyapu seluruh musuh. |
| **Lv 22** | **Meridian Lock** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `28 SP` | 1 Musuh | `a.atk * 2.0 - b.def * 0.2` | Paralyze (100%) | 📜 `Scroll: Meridian Lock` (`#451`) | Mengunci aliran darah -> Mengakibatkan Paralyze pasti. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Brawler ["Brawler"] --> Current ["Martial Artist (T3)"]
    Current --> Next_Monk ["Monk"]
```
