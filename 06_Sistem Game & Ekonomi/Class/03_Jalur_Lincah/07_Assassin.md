---
title: Assassin
class_id: 45
tier: 4
branch: Jalur Lincah (Ranged / Speed)
level_cap: 50
primary_role: Lethal Shadow & Poison Assassin
tags:
  - Class_Database
  - Tier_4
  - Lincah
---

# 🛡️ Database Kelas: Assassin
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Pembunuh terlatih yang menjadikan kesunyian, ketepatan, dan kejutan sebagai bagian utama dari setiap tugasnya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Assassin** |
| **Class ID Database** | `CID: 45` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Rogue` |
| **Promosi Lanjutan** | `Shadow Walker` |
| **Peran Utama** | `Lethal Shadow & Poison Assassin` |
| **Pertumbuhan Stat Alami** | `+1.8 AGI, +1.6 DEX, +1.2 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **4** | **2** | **8** | **6** | **9** | **3** |
| **Grade Evaluasi** | **Grade C** | **Grade D** | **Grade A** | **Grade B** | **Grade A** | **Grade D** |
| **Growth Rate Alami** | `+0.8/Lv` | `+0.4/Lv` | `+1.6/Lv` | `+1.2/Lv` | `+1.8/Lv` | `+0.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 AGI, +1.6 DEX, +1.2 LUK`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `115` | `Base 50 + (VIT 3 * 15) + (STR 4 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `43` | `Base 20 + (VIT 3 * 5) + (STR 4 * 2)` *(Preserved antar battle)* |
| **ATK** | `18` | `(STR 4 * 2) + (DEX 8 * 0.5)` |
| **DEF** | `11` | `Base 5 + (VIT 3 * 1.5) + (STR 4 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `9` | `Base 5 + (INT 2 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `18` | `Base 5 + (AGI 9 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.6%` | `85% + (DEX 8 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.1%` | `2% + (AGI 9 * 0.2%) + (LUK 6 * 0.05%)` |
| **Critical Rate (CRI)** | `5.2%` | `3% + (DEX 8 * 0.2%) + (LUK 6 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.2%` | `(LUK 6 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.8%` | `150% + (STR 4 * 0.3%) + (DEX 8 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.42%` | `3% + (AGI 9 * 0.04%) + (VIT 3 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Shadow Execution** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `35 SP` | 1 Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Shadow Execution` (`#575`) | Tikaman maut ke titik vital dengan garansi Critical. |
| **Lv 6** | **Shadow Clone Trick** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `28 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Shadow Clone Trick` (`#576`) | Bayangan ilusi: Menghindar 100% dari serangan musuh berikutnya. |
| **Lv 15** | **Omnislash Shadow Dance** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `55 SP` | Semua Musuh | `a.atk * 4.8 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Berpindah di antara bayangan menebas seisi ruangan. |
| **Lv 25** | **Abyssal Plague** | `P3: Multi-Target AoE` | `Skill` / `Dark` | `36 SP` | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Poison (100%) | 📜 `Scroll: Abyssal Plague` (`#577`) | Racun kutukan jurang maut -> Mengakibatkan Poison & Curse. |
| **Lv 35** | **Toxic Fog** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `34 SP` | Semua Musuh | *Non-Damage / Buff* | Blind (100%) | 📜 `Scroll: Toxic Fog` (`#578`) | Kabut racun pekat -> Mengakibatkan Blind & Poison ke seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Rogue ["Rogue"] --> Current ["Assassin (T4)"]
    Current --> Next_Shadow_Walker ["Shadow Walker"]
```
