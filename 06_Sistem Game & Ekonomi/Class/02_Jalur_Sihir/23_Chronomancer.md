---
title: Chronomancer
class_id: 49
tier: 6
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 70
primary_role: Time Distortion & Chronos Apocalypse Master
tags:
  - Class_Database
  - Tier_6
  - Sihir
---

# 🛡️ Database Kelas: Chronomancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 6` | **Batas Level:** `Lv. 1 – 70`

Penyihir langka yang mempelajari aliran waktu dan berani mengutak-atik urutan peristiwa yang seharusnya tidak disentuh.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Chronomancer** |
| **Class ID Database** | `CID: 49` |
| **Tier Penguasaan** | `Tier 6` *(Level Cap: Lv. 70)* |
| **Promosi Dari** | `Archmage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Time Distortion & Chronos Apocalypse Master` |
| **Pertumbuhan Stat Alami** | `+2.0 INT, +2.0 AGI, +1.6 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **3** | **10** | **8** | **5** | **10** | **6** |
| **Grade Evaluasi** | **Grade D** | **Grade S** | **Grade A** | **Grade C** | **Grade S** | **Grade B** |
| **Growth Rate Alami** | `+0.6/Lv` | `+2.0/Lv` | `+1.6/Lv` | `+1.0/Lv` | `+2.0/Lv` | `+1.2/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 INT, +2.0 AGI, +1.6 DEX`
* **Kurva EXP & Batas Level:** `Tier 6` *(Batas Maksimum: Lv. 70)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `155` | `Base 50 + (VIT 6 * 15) + (STR 3 * 5)` |
| **Max MP** | `100` | `Base 20 + (INT 10 * 8)` |
| **Max SP** | `56` | `Base 20 + (VIT 6 * 5) + (STR 3 * 2)` *(Preserved antar battle)* |
| **ATK** | `7` | `(STR 3 * 2) + (DEX 8 * 0.5)` |
| **DEF** | `15` | `Base 5 + (VIT 6 * 1.5) + (STR 3 * 0.5)` |
| **MAT** | `22` | `Base 2 + (INT 10 * 2)` |
| **MDF** | `21` | `Base 5 + (INT 10 * 1.2) + (VIT 6 * 0.8)` |
| **Action Speed** | `20` | `Base 5 + (AGI 10 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.6%` | `85% + (DEX 8 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.2%` | `2% + (AGI 10 * 0.2%) + (LUK 5 * 0.05%)` |
| **Critical Rate (CRI)** | `5.1%` | `3% + (DEX 8 * 0.2%) + (LUK 5 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.4%` | `(LUK 5 * 0.15%) + (VIT 6 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.5%` | `150% + (STR 3 * 0.3%) + (DEX 8 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.0%` | `100% + (VIT 6 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.18%` | `VIT 6 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.30%` | `INT 10 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.52%` | `3% + (AGI 10 * 0.04%) + (VIT 6 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Temporal Distortion** | `P1: Single Target Finisher` | `Black Magic` / `Neutral` | `55 MP` | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Slow (100%) | ⭐ **Eksklusif (Ultimate)** | Distorsi ruang waktu menunda giliran seluruh lawan -> Slow. |
| **Lv 10** | **Grand Haste** | `P2: Utility / Buff / Stance` | `Black Magic` / `None` | `50 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Grand Haste` (`#507`) | Mempercepat waktu party: AGI +50% selama 3 turn. |
| **Lv 25** | **Chronos Apocalypse: Time Stop** | `P4: Breaker / Status Infliction` | `Ultimate` / `Neutral` | `95 MP` | Semua Musuh | `a.mat * 6.0 - b.mdf * 0.05` | Stun (100%) | ⭐ **Eksklusif (Ultimate)** | Ultimate: Menghentikan waktu total, musuh kehilangan giliran mutlak. |
| **Lv 40** | **Rewind Fate** | `P3: Multi-Target AoE` | `White Magic` / `None` | `70 MP` | Semua Kawan | `a.mat * 3.0 + 300` | - | 📜 `Scroll: Rewind Fate` (`#508`) | Memutar balik waktu: Memulihkan HP party ke kondisi semula. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Archmage ["Archmage"] --> Current ["Chronomancer (T6)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
