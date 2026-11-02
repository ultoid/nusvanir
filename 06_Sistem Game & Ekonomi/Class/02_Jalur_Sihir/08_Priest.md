---
title: Priest
class_id: 32
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: High Priest of Sanctuary & Rebirth Healer
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Priest
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Rohaniwan tinggi yang menguasai doa dan mukjizat untuk menyembuhkan, melindungi, dan menuntun para pengikutnya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Priest** |
| **Class ID Database** | `CID: 32` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Cleric` |
| **Promosi Lanjutan** | `High Priest` |
| **Peran Utama** | `High Priest of Sanctuary & Rebirth Healer` |
| **Pertumbuhan Stat Alami** | `+1.6 INT, +1.6 VIT, +1.0 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **8** | **4** | **5** | **3** | **8** |
| **Grade Evaluasi** | **Grade D** | **Grade A** | **Grade C** | **Grade C** | **Grade D** | **Grade A** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.6/Lv` | `+0.8/Lv` | `+1.0/Lv` | `+0.6/Lv` | `+1.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.6 INT, +1.6 VIT, +1.0 LUK`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `180` | `Base 50 + (VIT 8 * 15) + (STR 2 * 5)` |
| **Max MP** | `84` | `Base 20 + (INT 8 * 8)` |
| **Max SP** | `64` | `Base 20 + (VIT 8 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `4` | `(STR 2 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `18` | `Base 5 + (VIT 8 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `18` | `Base 2 + (INT 8 * 2)` |
| **MDF** | `20` | `Base 5 + (INT 8 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.9%` | `2% + (AGI 3 * 0.2%) + (LUK 5 * 0.05%)` |
| **Critical Rate (CRI)** | `4.3%` | `3% + (DEX 4 * 0.2%) + (LUK 5 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.6%` | `(LUK 5 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.4%` | `150% + (STR 2 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.24%` | `INT 8 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.28%` | `3% + (AGI 3 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Sanctified Benediction** | `P1: Single Target Finisher` | `White Magic` / `Holy` | `38 MP` | Semua Kawan | `a.mat * 3.0 + 200` | - | 📜 `Scroll: Sanctified Benediction` (`#518`) | Berkah suci agung memulihkan HP seluruh party. |
| **Lv 6** | **Radiant Salvation** | `P2: Utility / Buff / Stance` | `White Magic` / `Holy` | `42 MP` | 1 Kawan | `a.mat * 6.0 + 400` | - | 📜 `Scroll: Radiant Salvation` (`#519`) | Penyelamatan jiwa memulihkan HP penuh 1 kawan. |
| **Lv 15** | **Arise** | `P5: Jurus Pamungkas (Ultimate)` | `White Magic` / `None` | `65 MP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Arise` (`#522`) | Membangkitkan kawan langsung dengan 100% HP penuh. |
| **Lv 25** | **Holy Mute** | `P3: Multi-Target AoE` | `White Magic` / `Holy` | `24 MP` | Semua Musuh | `a.mat * 1.8 - b.mdf * 0.2` | Silence (100%) | 📜 `Scroll: Holy Mute` (`#520`) | Kutukan suci menyegel seluruh sihir musuh -> Silence. |
| **Lv 35** | **Sanctified Absolution** | `P4: Breaker / Status Infliction` | `White Magic` / `None` | `36 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Sanctified Absolution` (`#521`) | Membersihkan seluruh status buruk pada seluruh party! |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Cleric ["Cleric"] --> Current ["Priest (T4)"]
    Current --> Next_High_Priest ["High Priest"]
```
