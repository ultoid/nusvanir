---
title: Archer
class_id: 40
tier: 2
branch: Jalur Lincah (Ranged / Speed)
level_cap: 30
primary_role: Precision Long-Range Marksman
tags:
  - Class_Database
  - Tier_2
  - Lincah
---

# 🛡️ Database Kelas: Archer
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Pemanah terlatih yang mengandalkan ketenangan, ketepatan, dan jarak untuk menjatuhkan musuh sebelum mereka mendekat.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Archer** |
| **Class ID Database** | `CID: 40` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Scout` |
| **Promosi Lanjutan** | `Ranger` |
| **Peran Utama** | `Precision Long-Range Marksman` |
| **Pertumbuhan Stat Alami** | `+1.2 DEX, +0.8 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **1** | **6** | **3** | **4** | **2** |
| **Grade Evaluasi** | **Grade D** | **Grade E** | **Grade B** | **Grade D** | **Grade C** | **Grade D** |
| **Growth Rate Alami** | `+0.4/Lv` | `+0.2/Lv` | `+1.2/Lv` | `+0.6/Lv` | `+0.8/Lv` | `+0.4/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.2 DEX, +0.8 AGI`
* **Kurva EXP & Batas Level:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `90` | `Base 50 + (VIT 2 * 15) + (STR 2 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `34` | `Base 20 + (VIT 2 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `13` | `(STR 2 * 2) + (DEX 6 * 0.5)` |
| **DEF** | `9` | `Base 5 + (VIT 2 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `7` | `Base 5 + (INT 1 * 1.2) + (VIT 2 * 0.8)` |
| **Action Speed** | `11` | `Base 5 + (AGI 4 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.2%` | `85% + (DEX 6 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.9%` | `2% + (AGI 4 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.5%` | `3% + (DEX 6 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.6%` | `(LUK 3 * 0.15%) + (VIT 2 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.8%` | `150% + (STR 2 * 0.3%) + (DEX 6 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.0%` | `100% + (VIT 2 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.06%` | `VIT 2 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.20%` | `3% + (AGI 4 * 0.04%) + (VIT 2 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Bow`, `Crossbow`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Pin Down** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `14 SP` | 1 Musuh | `a.atk * 1.4 - b.def * 0.3` | Slow (100%) | 📜 `Scroll: Pin Down` (`#548`) | Menembak kaki lawan -> Mengakibatkan Slow. |
| **Lv 5** | **Piercing Arrow** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `a.atk * 2.0 - b.def * 0.2` | - | 📜 `Scroll: Piercing Arrow` (`#549`) | Tembakan busur menembus 25% DEF target. |
| **Lv 10** | **Eagle Eye** | `P3: Multi-Target AoE` | `Skill` / `None` | `10 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Eagle Eye` (`#550`) | Fokus bidik: Hit Rate +30% & Critical Rate +20% (3 turn). |
| **Lv 18** | **Scatter Shot** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `20 SP` | Semua Musuh | `a.atk * 1.3 - b.def * 0.4` | - | 📜 `Scroll: Scatter Shot` (`#551`) | Menembakkan hujan panah ke seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Scout ["Scout"] --> Current ["Archer (T2)"]
    Current --> Next_Ranger ["Ranger"]
```
