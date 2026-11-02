---
title: Brahma
class_id: 15
tier: 5
branch: Jalur Fisik (Melee / Tank)
level_cap: 60
primary_role: Supreme Chi Incarnate & Meridian Annihilator
tags:
  - Class_Database
  - Tier_5
  - Fisik
---

# 🛡️ Database Kelas: Brahma
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Mahaguru bela diri yang telah menempuh disiplin tertinggi hingga tenaga batinnya mampu menandingi kekuatan senjata.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Brahma** |
| **Class ID Database** | `CID: 15` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Monk` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Supreme Chi Incarnate & Meridian Annihilator` |
| **Pertumbuhan Stat Alami** | `+2.0 AGI, +1.6 STR, +1.2 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **8** | **4** | **6** | **3** | **10** | **5** |
| **Grade Evaluasi** | **Grade A** | **Grade C** | **Grade B** | **Grade D** | **Grade S** | **Grade C** |
| **Growth Rate Alami** | `+1.6/Lv` | `+0.8/Lv` | `+1.2/Lv` | `+0.6/Lv` | `+2.0/Lv` | `+1.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 AGI, +1.6 STR, +1.2 DEX`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `165` | `Base 50 + (VIT 5 * 15) + (STR 8 * 5)` |
| **Max MP** | `52` | `Base 20 + (INT 4 * 8)` |
| **Max SP** | `61` | `Base 20 + (VIT 5 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `19` | `(STR 8 * 2) + (DEX 6 * 0.5)` |
| **DEF** | `16` | `Base 5 + (VIT 5 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `10` | `Base 2 + (INT 4 * 2)` |
| **MDF** | `13` | `Base 5 + (INT 4 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `20` | `Base 5 + (AGI 10 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.2%` | `85% + (DEX 6 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.2%` | `2% + (AGI 10 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.5%` | `3% + (DEX 6 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 3 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.6%` | `150% + (STR 8 * 0.3%) + (DEX 6 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.12%` | `INT 4 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.50%` | `3% + (AGI 10 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Spear`, `Gloves`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **108 Lotus Strikes** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `50 SP` | 1 Musuh | `(a.atk * 0.6 - b.def * 0.05) * 8` | - | ⭐ **Eksklusif (Ultimate)** | 8 pukulan teratai suci garansi Critical. |
| **Lv 8** | **State of Nirvana** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `40 SP` | Diri Sendiri | *Non-Damage / Buff* | - | ⭐ **Eksklusif (Ultimate)** | Kondisi nirwana: Memulihkan 100% SP + Kebal semua status (3 turn). |
| **Lv 20** | **Supreme Chi Void** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `60 SP` | 1 Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Pukulan kehampaan absolut Brahma melenyapkan eksistensi. |
| **Lv 32** | **Asura Wrath Wave** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `46 SP` | Semua Musuh | `a.atk * 3.2 - b.def * 0.15` | - | 📜 `Scroll: Asura Wrath Wave` (`#456`) | Ledakan hawa murni membabat seluruh musuh. |
| **Lv 45** | **Meridian Annihilation** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `48 SP` | 1 Musuh | `a.atk * 3.8 - b.def * 0.05` | Stun (100%) | 📜 `Scroll: Meridian Annihilation` (`#457`) | Menghancurkan seluruh titik cakra lawan -> Mengakibatkan Stun. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Monk ["Monk"] --> Current ["Brahma (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
