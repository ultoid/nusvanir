---
title: Shadow Walker
class_id: 47
tier: 5
branch: Jalur Lincah (Ranged / Speed)
level_cap: 60
primary_role: Thousand Blades & Eclipse Shadow Walker
tags:
  - Class_Database
  - Tier_5
  - Lincah
---

# 🛡️ Database Kelas: Shadow Walker
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Pengelana bayangan yang menguasai gerak senyap, penyamaran, dan cara bergerak tanpa meninggalkan jejak.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Shadow Walker** |
| **Class ID Database** | `CID: 47` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Assassin` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Thousand Blades & Eclipse Shadow Walker` |
| **Pertumbuhan Stat Alami** | `+3 AGI, +2 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **28** | **10** | **55** | **38** | **70** | **24** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 AGI, +2 DEX`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `550` | `Base 50 + (VIT 24 * 15) + (STR 28 * 5)` |
| **Max MP** | `100` | `Base 20 + (INT 10 * 8)` |
| **Max SP** | `196` | `Base 20 + (VIT 24 * 5) + (STR 28 * 2)` *(Preserved antar battle)* |
| **ATK** | `124` | `(STR 28 * 2) + (DEX 55 * 0.5)` |
| **DEF** | `55` | `Base 5 + (VIT 24 * 1.5) + (STR 28 * 0.5)` |
| **MAT** | `22` | `Base 2 + (INT 10 * 2)` |
| **MDF** | `36` | `Base 5 + (INT 10 * 1.2) + (VIT 24 * 0.8)` |
| **Action Speed** | `110` | `Base 5 + (AGI 70 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `96.0%` | `85% + (DEX 55 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `17.9%` | `2% + (AGI 70 * 0.2%) + (LUK 38 * 0.05%)` |
| **Critical Rate (CRI)** | `17.8%` | `3% + (DEX 55 * 0.2%) + (LUK 38 * 0.1%)` |
| **Critical Evasion (CEV)** | `8.1%` | `(LUK 38 * 0.15%) + (VIT 24 * 0.1%)` |
| **Critical Damage (CDMG)** | `169.4%` | `150% + (STR 28 * 0.3%) + (DEX 55 * 0.2%)` |
| **Guard Efficiency (GRD)** | `112.0%` | `100% + (VIT 24 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.72%` | `VIT 24 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.30%` | `INT 10 * 0.03%` |
| **SP Regen / Turn (TRG)** | `6.28%` | `3% + (AGI 70 * 0.04%) + (VIT 24 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Phantom Assassinate** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `46 SP` | 1 Musuh | `a.atk * 4.6 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Tikaman siluman melenyapkan musuh, menembus 50% DEF. |
| **Lv 52** | **Shadow Eclipse** | `P2: Utility / Buff / Stance` | `Skill` / `Dark` | `40 SP` | Semua Musuh | `a.atk * 2.5 - b.def * 0.1` | Blind (100%) | 📜 `Scroll: Shadow Eclipse` (`#579`) | Gerhana bayangan menenggelamkan arena -> Blind seluruh lawan. |
| **Lv 55** | **Phantom Step** | `P3: Multi-Target AoE` | `Skill` / `None` | `35 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Phantom Step` (`#580`) | Langkah hantu: Kecepatan (AGI) +50% dan Critical +40%. |
| **Lv 58** | **Death Mark Extraction** | `P4: Breaker / Status Infliction` | `Skill` / `Dark` | `50 SP` | 1 Musuh | `a.atk * 3.8 - b.def * 0.05` | - | 📜 `Scroll: Death Mark Extraction` (`#581`) | Mengekstrak tanda maut: Memulihkan 50% damage dealt ke HP user. |
| **Lv 60** | **Thousand Blades of Death** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `60 SP` | Semua Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Ribuan bilah bayangan memenggal seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Assassin ["Assassin"] --> Current ["Shadow Walker (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
