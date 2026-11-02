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
| **Pertumbuhan Stat Alami** | `+1 DEX, +1 AGI, +1 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **3** | **1** | **8** | **5** | **8** | **3** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+1 DEX, +1 AGI, +1 LUK`
* **Kurva EXP Kelas:** `Tier 1` *(Batas Maksimum: Lv. 10)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `110` | `Base 50 + (VIT 3 * 15) + (STR 3 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `41` | `Base 20 + (VIT 3 * 5) + (STR 3 * 2)` *(Preserved antar battle)* |
| **ATK** | `17` | `(STR 3 * 2) + (DEX 8 * 0.5)` |
| **DEF** | `10` | `Base 5 + (VIT 3 * 1.5) + (STR 3 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `8` | `Base 5 + (INT 1 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `17` | `Base 5 + (AGI 8 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.6%` | `85% + (DEX 8 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.9%` | `2% + (AGI 8 * 0.2%) + (LUK 5 * 0.05%)` |
| **Critical Rate (CRI)** | `5.1%` | `3% + (DEX 8 * 0.2%) + (LUK 5 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.1%` | `(LUK 5 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.5%` | `150% + (STR 3 * 0.3%) + (DEX 8 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.38%` | `3% + (AGI 8 * 0.04%) + (VIT 3 * 0.02%)` |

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
