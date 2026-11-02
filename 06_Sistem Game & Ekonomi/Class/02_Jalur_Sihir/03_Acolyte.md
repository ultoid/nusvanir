---
title: Acolyte
class_id: 19
tier: 2
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 30
primary_role: Healer & Holy Blessing Support
tags:
  - Class_Database
  - Tier_2
  - Sihir
---

# 🛡️ Database Kelas: Acolyte
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Pelayan muda jalan suci yang belajar menyalurkan doa, pemulihan, dan perlindungan melalui keyakinannya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Acolyte** |
| **Class ID Database** | `CID: 19` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Apprentice` |
| **Promosi Lanjutan** | `Cleric` |
| **Peran Utama** | `Healer & Holy Blessing Support` |
| **Pertumbuhan Stat Alami** | `+1.0 INT, +1.0 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **1** | **5** | **2** | **3** | **2** | **5** |
| **Grade Evaluasi** | **Grade E** | **Grade C** | **Grade D** | **Grade D** | **Grade D** | **Grade C** |
| **Growth Rate Alami** | `+0.2/Lv` | `+1.0/Lv` | `+0.4/Lv` | `+0.6/Lv` | `+0.4/Lv` | `+1.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.0 INT, +1.0 VIT`
* **Kurva EXP & Batas Level:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `130` | `Base 50 + (VIT 5 * 15) + (STR 1 * 5)` |
| **Max MP** | `60` | `Base 20 + (INT 5 * 8)` |
| **Max SP** | `47` | `Base 20 + (VIT 5 * 5) + (STR 1 * 2)` *(Preserved antar battle)* |
| **ATK** | `2` | `(STR 1 * 2) + (DEX 2 * 0.5)` |
| **DEF** | `12` | `Base 5 + (VIT 5 * 1.5) + (STR 1 * 0.5)` |
| **MAT** | `12` | `Base 2 + (INT 5 * 2)` |
| **MDF** | `15` | `Base 5 + (INT 5 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.4%` | `85% + (DEX 2 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.5%` | `2% + (AGI 2 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `3.7%` | `3% + (DEX 2 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 3 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `150.7%` | `150% + (STR 1 * 0.3%) + (DEX 2 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.15%` | `INT 5 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.18%` | `3% + (AGI 2 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Pray** | `P1: Single Target Finisher` | `White Magic` / `Holy` | `14 MP` | Semua Kawan | `a.mat * 1.2 + 40` | - | 📜 `Scroll: Pray` (`#509`) | Doa pemulihan lembut untuk seluruh kawan. |
| **Lv 5** | **Purify Status** | `P2: Utility / Buff / Stance` | `White Magic` / `None` | `12 MP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Purify Status` (`#510`) | Menghapus 1 efek status buruk pada kawan. |
| **Lv 10** | **Healing Light** | `P3: Multi-Target AoE` | `White Magic` / `Holy` | `16 MP` | 1 Kawan | `a.mat * 3.2 + 150` | - | 📜 `Scroll: Healing Light` (`#511`) | Sinar suci memulihkan HP target secara signifikan. |
| **Lv 18** | **Sacred Ward** | `P4: Breaker / Status Infliction` | `White Magic` / `Holy` | `18 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Sacred Ward` (`#512`) | Perisai doa: Meningkatkan MDF seluruh party +25%. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Apprentice ["Apprentice"] --> Current ["Acolyte (T2)"]
    Current --> Next_Cleric ["Cleric"]
```
