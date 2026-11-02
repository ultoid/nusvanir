---
title: Scout
class_id: 39
tier: 1
branch: Jalur Lincah (Ranged / Speed)
level_cap: 10
primary_role: Pengintai Alam & Penjelajah Cepat
tags:
  - Class_Database
  - Tier_1
  - Lincah
---

# 🛡️ Database Kelas: Scout
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 1` | **Batas Level:** `Lv. 1 – 10`

Penjelajah cekatan yang mengandalkan pengamatan, gerak cepat, dan kemampuan membaca medan untuk menghindari bahaya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Scout** |
| **Class ID Database** | `CID: 39` |
| **Tier Penguasaan** | `Tier 1` *(Level Cap: Lv. 10)* |
| **Promosi Dari** | `—` |
| **Promosi Lanjutan** | `Archer, Thief` |
| **Peran Utama** | `Pengintai Alam & Penjelajah Cepat` |
| **Pertumbuhan Stat Alami** | `+0.8 DEX, +0.8 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **1** | **4** | **2** | **4** | **2** |
| **Grade Evaluasi** | **Grade D** | **Grade E** | **Grade C** | **Grade D** | **Grade C** | **Grade D** |
| **Growth Rate Alami** | `+0.4/Lv` | `+0.2/Lv` | `+0.8/Lv` | `+0.4/Lv` | `+0.8/Lv` | `+0.4/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+0.8 DEX, +0.8 AGI`
* **Kurva EXP & Batas Level:** `Tier 1` *(Batas Maksimum: Lv. 10)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `90` | `Base 50 + (VIT 2 * 15) + (STR 2 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `34` | `Base 20 + (VIT 2 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `9` | `(STR 2 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `9` | `Base 5 + (VIT 2 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `7` | `Base 5 + (INT 1 * 1.2) + (VIT 2 * 0.8)` |
| **Action Speed** | `11` | `Base 5 + (AGI 4 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.9%` | `2% + (AGI 4 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `4.0%` | `3% + (DEX 4 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.5%` | `(LUK 2 * 0.15%) + (VIT 2 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.4%` | `150% + (STR 2 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.0%` | `100% + (VIT 2 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.06%` | `VIT 2 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.20%` | `3% + (AGI 4 * 0.04%) + (VIT 2 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Bow`, `Crossbow`, `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Quick Shot** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `12 SP` | 1 Musuh | `a.atk * 1.4 - b.def * 0.4` | - | 📜 `Scroll: Quick Shot` (`#544`) | Tembakan panah cepat jarak jauh. |
| **Lv 1** | **Quick Stab** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `10 SP` | 1 Musuh | `a.atk * 1.3 - b.def * 0.4` | - | 📜 `Scroll: Quick Stab` (`#545`) | Tikaman belati kilat memanfaatkan kelincahan. |
| **Lv 4** | **Poison Tip** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `12 SP` | 1 Musuh | `a.atk * 1.2 - b.def * 0.3` | Poison (100%) | 📜 `Scroll: Poison Tip` (`#546`) | Melumuri racun pada senjata -> Mengakibatkan Poison. |
| **Lv 6** | **Pocket Sand** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `10 SP` | 1 Musuh | `a.atk * 0.8 - b.def * 0.5` | Blind (100%) | 📜 `Scroll: Pocket Sand` (`#547`) | Melempar pasir ke mata -> Mengakibatkan Blind (HIT -50%). |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Origin ["Awal Petualangan"] --> Current ["Scout (T1)"]
    Current --> Next_Archer ["Archer"]
    Current --> Next_Thief ["Thief"]
```
