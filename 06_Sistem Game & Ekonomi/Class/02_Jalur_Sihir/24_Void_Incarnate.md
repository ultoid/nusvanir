---
title: Void Incarnate
class_id: 50
tier: 6
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 70
primary_role: Void Incarnate & Absolute Matter Annihilator
tags:
  - Class_Database
  - Tier_6
  - Sihir
---

# 🛡️ Database Kelas: Void Incarnate
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 6` | **Batas Level:** `Lv. 1 – 70`

Sosok yang telah menyatu dengan kekuatan Void, menjadi keberadaan asing yang sulit lagi disebut sepenuhnya fana.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Void Incarnate** |
| **Class ID Database** | `CID: 50` |
| **Tier Penguasaan** | `Tier 6` *(Level Cap: Lv. 70)* |
| **Promosi Dari** | `Warlock` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Void Incarnate & Absolute Matter Annihilator` |
| **Pertumbuhan Stat Alami** | `+2.0 INT, +2.0 LUK, +1.6 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **4** | **10** | **7** | **10** | **5** | **8** |
| **Grade Evaluasi** | **Grade C** | **Grade S** | **Grade B** | **Grade S** | **Grade C** | **Grade A** |
| **Growth Rate Alami** | `+0.8/Lv` | `+2.0/Lv` | `+1.4/Lv` | `+2.0/Lv` | `+1.0/Lv` | `+1.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 INT, +2.0 LUK, +1.6 VIT`
* **Kurva EXP & Batas Level:** `Tier 6` *(Batas Maksimum: Lv. 70)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `190` | `Base 50 + (VIT 8 * 15) + (STR 4 * 5)` |
| **Max MP** | `100` | `Base 20 + (INT 10 * 8)` |
| **Max SP** | `68` | `Base 20 + (VIT 8 * 5) + (STR 4 * 2)` *(Preserved antar battle)* |
| **ATK** | `7` | `(STR 4 * 2) + (DEX 7 * 0.5)` |
| **DEF** | `19` | `Base 5 + (VIT 8 * 1.5) + (STR 4 * 0.5)` |
| **MAT** | `22` | `Base 2 + (INT 10 * 2)` |
| **MDF** | `23` | `Base 5 + (INT 10 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `12` | `Base 5 + (AGI 5 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.4%` | `85% + (DEX 7 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.5%` | `2% + (AGI 5 * 0.2%) + (LUK 10 * 0.05%)` |
| **Critical Rate (CRI)** | `5.4%` | `3% + (DEX 7 * 0.2%) + (LUK 10 * 0.1%)` |
| **Critical Evasion (CEV)** | `2.3%` | `(LUK 10 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.6%` | `150% + (STR 4 * 0.3%) + (DEX 7 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.30%` | `INT 10 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.36%` | `3% + (AGI 5 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Rune`, `Staff`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Event Horizon** | `P1: Single Target Finisher` | `Black Magic` / `Dark` | `65 MP` | Semua Musuh | `a.mat * 4.0 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Cakrawala peristiwa: Mengabaikan 50% MDF seluruh musuh. |
| **Lv 10** | **Nihility Rupture** | `P2: Utility / Buff / Stance` | `Black Magic` / `Dark` | `70 MP` | 1 Musuh | `a.mat * 4.8 - b.mdf * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Sobekan kehampaan kosmik mengabaikan 100% MDF lawan. |
| **Lv 25** | **Void Annihilation: Absolute Zero Matter** | `P4: Breaker / Status Infliction` | `Ultimate` / `Dark` | `95 MP` | Semua Musuh | `a.mat * 6.5` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Lenyapnya segala materi dan eksistensi di hadapan ketiadaan. |
| **Lv 40** | **Black Hole Collapse** | `P3: Multi-Target AoE` | `Black Magic` / `Dark` | `80 MP` | Semua Musuh | `a.mat * 4.5 - b.mdf * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Runtuhnya lubang hitam menelan seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Warlock ["Warlock"] --> Current ["Void Incarnate (T6)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
