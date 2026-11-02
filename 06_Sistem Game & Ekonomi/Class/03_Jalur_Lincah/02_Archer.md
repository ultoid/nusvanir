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
| **Pertumbuhan Stat Alami** | `+2 DEX, +1 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **6** | **2** | **16** | **7** | **12** | **6** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 DEX, +1 AGI`
* **Kurva EXP Kelas:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `170` | `Base 50 + (VIT 6 * 15) + (STR 6 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `62` | `Base 20 + (VIT 6 * 5) + (STR 6 * 2)` *(Preserved antar battle)* |
| **ATK** | `35` | `(STR 6 * 2) + (DEX 16 * 0.5)` |
| **DEF** | `17` | `Base 5 + (VIT 6 * 1.5) + (STR 6 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `11` | `Base 5 + (INT 2 * 1.2) + (VIT 6 * 0.8)` |
| **Action Speed** | `23` | `Base 5 + (AGI 12 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `88.2%` | `85% + (DEX 16 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.8%` | `2% + (AGI 12 * 0.2%) + (LUK 7 * 0.05%)` |
| **Critical Rate (CRI)** | `6.9%` | `3% + (DEX 16 * 0.2%) + (LUK 7 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.7%` | `(LUK 7 * 0.15%) + (VIT 6 * 0.1%)` |
| **Critical Damage (CDMG)** | `155.0%` | `150% + (STR 6 * 0.3%) + (DEX 16 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.0%` | `100% + (VIT 6 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.18%` | `VIT 6 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.60%` | `3% + (AGI 12 * 0.04%) + (VIT 6 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Bow`, `Crossbow`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 7** | **Pin Down** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `14 SP` | 1 Musuh | `a.atk * 1.4 - b.def * 0.3` | Slow (100%) | 📜 `Scroll: Pin Down` (`#548`) | Menembak kaki lawan -> Mengakibatkan Slow. |
| **Lv 10** | **Piercing Arrow** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `a.atk * 2.0 - b.def * 0.2` | - | 📜 `Scroll: Piercing Arrow` (`#549`) | Tembakan busur menembus 25% DEF target. |
| **Lv 12** | **Eagle Eye** | `P3: Multi-Target AoE` | `Skill` / `None` | `10 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Eagle Eye` (`#550`) | Fokus bidik: Hit Rate +30% & Critical Rate +20% (3 turn). |
| **Lv 15** | **Scatter Shot** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `20 SP` | Semua Musuh | `a.atk * 1.3 - b.def * 0.4` | - | 📜 `Scroll: Scatter Shot` (`#551`) | Menembakkan hujan panah ke seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Scout ["Scout"] --> Current ["Archer (T2)"]
    Current --> Next_Ranger ["Ranger"]
```
