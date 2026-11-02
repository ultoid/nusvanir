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
| **Pertumbuhan Stat Alami** | `+2.0 AGI, +1.6 DEX, +1.4 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **5** | **2** | **8** | **7** | **10** | **4** |
| **Grade Evaluasi** | **Grade C** | **Grade D** | **Grade A** | **Grade B** | **Grade S** | **Grade C** |
| **Growth Rate Alami** | `+1.0/Lv` | `+0.4/Lv` | `+1.6/Lv` | `+1.4/Lv` | `+2.0/Lv` | `+0.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 AGI, +1.6 DEX, +1.4 LUK`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `135` | `Base 50 + (VIT 4 * 15) + (STR 5 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `50` | `Base 20 + (VIT 4 * 5) + (STR 5 * 2)` *(Preserved antar battle)* |
| **ATK** | `18` | `(STR 5 * 2) + (DEX 8 * 0.5)` |
| **DEF** | `13` | `Base 5 + (VIT 4 * 1.5) + (STR 5 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `10` | `Base 5 + (INT 2 * 1.2) + (VIT 4 * 0.8)` |
| **Action Speed** | `20` | `Base 5 + (AGI 10 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.6%` | `85% + (DEX 8 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.3%` | `2% + (AGI 10 * 0.2%) + (LUK 7 * 0.05%)` |
| **Critical Rate (CRI)** | `5.3%` | `3% + (DEX 8 * 0.2%) + (LUK 7 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.5%` | `(LUK 7 * 0.15%) + (VIT 4 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.1%` | `150% + (STR 5 * 0.3%) + (DEX 8 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.0%` | `100% + (VIT 4 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.12%` | `VIT 4 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.48%` | `3% + (AGI 10 * 0.04%) + (VIT 4 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Phantom Assassinate** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `46 SP` | 1 Musuh | `a.atk * 4.6 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Tikaman siluman melenyapkan musuh, menembus 50% DEF. |
| **Lv 8** | **Shadow Eclipse** | `P2: Utility / Buff / Stance` | `Skill` / `Dark` | `40 SP` | Semua Musuh | `a.atk * 2.5 - b.def * 0.1` | Blind (100%) | 📜 `Scroll: Shadow Eclipse` (`#579`) | Gerhana bayangan menenggelamkan arena -> Blind seluruh lawan. |
| **Lv 20** | **Thousand Blades of Death** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `60 SP` | Semua Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Ribuan bilah bayangan memenggal seluruh musuh. |
| **Lv 32** | **Phantom Step** | `P3: Multi-Target AoE` | `Skill` / `None` | `35 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Phantom Step` (`#580`) | Langkah hantu: Kecepatan (AGI) +50% dan Critical +40%. |
| **Lv 45** | **Death Mark Extraction** | `P4: Breaker / Status Infliction` | `Skill` / `Dark` | `50 SP` | 1 Musuh | `a.atk * 3.8 - b.def * 0.05` | - | 📜 `Scroll: Death Mark Extraction` (`#581`) | Mengekstrak tanda maut: Memulihkan 50% damage dealt ke HP user. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Assassin ["Assassin"] --> Current ["Shadow Walker (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
