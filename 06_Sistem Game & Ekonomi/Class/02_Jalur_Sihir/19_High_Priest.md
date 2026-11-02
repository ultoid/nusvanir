---
title: High Priest
class_id: 35
tier: 5
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 60
primary_role: Supreme Miracle & Divine Rebirth High Priest
tags:
  - Class_Database
  - Tier_5
  - Sihir
---

# 🛡️ Database Kelas: High Priest
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Pemuka suci yang dihormati karena kedalaman iman, kekuatan mukjizat, dan pengaruhnya di kalangan umat.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **High Priest** |
| **Class ID Database** | `CID: 35` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Priest` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Supreme Miracle & Divine Rebirth High Priest` |
| **Pertumbuhan Stat Alami** | `+2.0 VIT, +1.8 INT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **9** | **5** | **6** | **3** | **10** |
| **Grade Evaluasi** | **Grade D** | **Grade A** | **Grade C** | **Grade B** | **Grade D** | **Grade S** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.8/Lv` | `+1.0/Lv` | `+1.2/Lv` | `+0.6/Lv` | `+2.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 VIT, +1.8 INT`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `210` | `Base 50 + (VIT 10 * 15) + (STR 2 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `74` | `Base 20 + (VIT 10 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `4` | `(STR 2 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `21` | `Base 5 + (VIT 10 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `23` | `Base 5 + (INT 9 * 1.2) + (VIT 10 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.9%` | `2% + (AGI 3 * 0.2%) + (LUK 6 * 0.05%)` |
| **Critical Rate (CRI)** | `4.6%` | `3% + (DEX 5 * 0.2%) + (LUK 6 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.9%` | `(LUK 6 * 0.15%) + (VIT 10 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.6%` | `150% + (STR 2 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `105.0%` | `100% + (VIT 10 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.30%` | `VIT 10 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.32%` | `3% + (AGI 3 * 0.04%) + (VIT 10 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Divine Miracle Shower** | `P1: Single Target Finisher` | `White Magic` / `Holy` | `55 MP` | Semua Kawan | `a.mat * 4.0 + 350` | - | 📜 `Scroll: Divine Miracle Shower` (`#523`) | Hujan mukjizat menyembuhkan seluruh party secara masif. |
| **Lv 8** | **Grace of Sang Hyang** | `P2: Utility / Buff / Stance` | `White Magic` / `Holy` | `60 MP` | 1 Kawan | `a.mat * 8.0 + 800` | - | 📜 `Scroll: Grace of Sang Hyang` (`#524`) | Rahmat tertinggi Sang Hyang memulihkan jiwa dan raga. |
| **Lv 20** | **Miracle of Rebirth** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Holy` | `90 MP` | Semua Kawan | `a.mat * 5.0 + 500` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Full Party Revive + Full HP Recovery. |
| **Lv 32** | **Divine Exorcism** | `P3: Multi-Target AoE` | `White Magic` / `Holy` | `45 MP` | 1 Musuh | `a.mat * 4.5 - b.mdf * 0.1` | - | 📜 `Scroll: Divine Exorcism` (`#525`) | Pengusiran roh jahat berdaya serang suci mutlak. |
| **Lv 45** | **Mass Resurrection** | `P4: Breaker / Status Infliction` | `White Magic` / `None` | `80 MP` | Semua Kawan | *Non-Damage / Buff* | - | ⭐ **Eksklusif (Ultimate)** | Membangkitkan seluruh kawan yang gugur di medan laga. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Priest ["Priest"] --> Current ["High Priest (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
