---
title: Beastmaster
class_id: 46
tier: 5
branch: Jalur Lincah (Ranged / Speed)
level_cap: 60
primary_role: Behemoth Commander & Primordial Beastmaster
tags:
  - Class_Database
  - Tier_5
  - Lincah
---

# 🛡️ Database Kelas: Beastmaster
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Penjinak makhluk yang membangun ikatan dengan binatang liar dan menjadikan kepercayaan sebagai kekuatan dalam pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Beastmaster** |
| **Class ID Database** | `CID: 46` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Ranger` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Behemoth Commander & Primordial Beastmaster` |
| **Pertumbuhan Stat Alami** | `+1.8 DEX, +1.8 VIT, +1.4 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **7** | **3** | **9** | **5** | **6** | **9** |
| **Grade Evaluasi** | **Grade B** | **Grade D** | **Grade A** | **Grade C** | **Grade B** | **Grade A** |
| **Growth Rate Alami** | `+1.4/Lv` | `+0.6/Lv` | `+1.8/Lv` | `+1.0/Lv` | `+1.2/Lv` | `+1.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 DEX, +1.8 VIT, +1.4 STR`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `220` | `Base 50 + (VIT 9 * 15) + (STR 7 * 5)` |
| **Max MP** | `44` | `Base 20 + (INT 3 * 8)` |
| **Max SP** | `79` | `Base 20 + (VIT 9 * 5) + (STR 7 * 2)` *(Preserved antar battle)* |
| **ATK** | `21` | `(STR 7 * 2) + (DEX 9 * 0.5)` |
| **DEF** | `21` | `Base 5 + (VIT 9 * 1.5) + (STR 7 * 0.5)` |
| **MAT** | `8` | `Base 2 + (INT 3 * 2)` |
| **MDF** | `15` | `Base 5 + (INT 3 * 1.2) + (VIT 9 * 0.8)` |
| **Action Speed** | `14` | `Base 5 + (AGI 6 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.8%` | `85% + (DEX 9 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.5%` | `2% + (AGI 6 * 0.2%) + (LUK 5 * 0.05%)` |
| **Critical Rate (CRI)** | `5.3%` | `3% + (DEX 9 * 0.2%) + (LUK 5 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.6%` | `(LUK 5 * 0.15%) + (VIT 9 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.9%` | `150% + (STR 7 * 0.3%) + (DEX 9 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.5%` | `100% + (VIT 9 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.27%` | `VIT 9 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.09%` | `INT 3 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.42%` | `3% + (AGI 6 * 0.04%) + (VIT 9 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Bow`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Call of Lupine** | `P1: Single Target Finisher` | `Summon` / `Neutral` | `35 SP` | 1 Musuh | `a.atk * 3.2 - b.def * 0.1` | Bleed (100%) | 📜 `Scroll: Call of Lupine` (`#560`) | Komando serigala buas menerkam mangsa -> Bleed. |
| **Lv 8** | **Falcon Strike** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `32 SP` | 1 Musuh | `a.atk * 3.0 - b.def * 0.1` | Blind (100%) | 📜 `Scroll: Falcon Strike` (`#561`) | Serangan rajawali menukik membutakan musuh -> Blind. |
| **Lv 20** | **Wrath of the Wild Primordial** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `60 SP` | Semua Musuh | `a.atk * 5.5 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Amarah satwa liar primordial menginjak-injak musuh. |
| **Lv 32** | **Wild Stride Aura** | `P3: Multi-Target AoE` | `Skill` / `None` | `30 SP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Wild Stride Aura` (`#562`) | Aura keliaran alam: Meningkatkan ATK dan AGI party +25%. |
| **Lv 45** | **Behemoth Command** | `P4: Breaker / Status Infliction` | `Summon` / `Neutral` | `45 SP` | Semua Musuh | `a.atk * 3.8 - b.def * 0.1` | - | 📜 `Scroll: Behemoth Command` (`#563`) | Auman monster purba meremukkan seluruh lawan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Ranger ["Ranger"] --> Current ["Beastmaster (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
