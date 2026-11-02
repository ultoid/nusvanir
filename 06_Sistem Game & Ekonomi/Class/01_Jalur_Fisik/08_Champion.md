---
title: Champion
class_id: 8
tier: 4
branch: Jalur Fisik (Melee / Tank)
level_cap: 50
primary_role: Offensive Juggernaut Tank
tags:
  - Class_Database
  - Tier_4
  - Fisik
---

# 🛡️ Database Kelas: Champion
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Pejuang unggulan yang dikenal karena keberanian, ketangguhan, dan kemenangan yang ditempa dari banyak pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Champion** |
| **Class ID Database** | `CID: 8` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mercenary` |
| **Promosi Lanjutan** | `Berserker` |
| **Peran Utama** | `Offensive Juggernaut Tank` |
| **Pertumbuhan Stat Alami** | `+1.8 STR, +1.6 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **9** | **2** | **5** | **2** | **4** | **8** |
| **Grade Evaluasi** | **Grade A** | **Grade D** | **Grade C** | **Grade D** | **Grade C** | **Grade A** |
| **Growth Rate Alami** | `+1.8/Lv` | `+0.4/Lv` | `+1.0/Lv` | `+0.4/Lv` | `+0.8/Lv` | `+1.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 STR, +1.6 VIT`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `215` | `Base 50 + (VIT 8 * 15) + (STR 9 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `78` | `Base 20 + (VIT 8 * 5) + (STR 9 * 2)` *(Preserved antar battle)* |
| **ATK** | `20` | `(STR 9 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `21` | `Base 5 + (VIT 8 * 1.5) + (STR 9 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `13` | `Base 5 + (INT 2 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `11` | `Base 5 + (AGI 4 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.9%` | `2% + (AGI 4 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `4.2%` | `3% + (DEX 5 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.1%` | `(LUK 2 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.7%` | `150% + (STR 9 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.32%` | `3% + (AGI 4 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`, `Axe`
* **Zirah & Pelindung:** `Heavy Armor`, `Basic Clothes`, `Light Shield`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Sovereign Execution** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `36 SP` | 1 Musuh | `a.atk * 3.4 - b.def * 0.2` | - | 📜 `Scroll: Sovereign Execution` (`#412`) | Tebasan algojo kerajaan berdaya hancur dahsyat. |
| **Lv 6** | **King's Dominion** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `30 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: King's Dominion` (`#413`) | Wibawa sang raja: Meningkatkan ATK & DEF party sebesar 20% (3 turn). |
| **Lv 15** | **Mandala Execution** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `55 SP` | 1 Musuh | `a.atk * 5.0 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tebasan penghakiman mandala dengan garansi Critical. |
| **Lv 25** | **Kingdom's Wrath** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `42 SP` | Semua Musuh | `a.atk * 2.8 - b.def * 0.2` | - | 📜 `Scroll: Kingdom's Wrath` (`#414`) | Tebasan badai kerajaan menghancurkan seluruh barisan musuh. |
| **Lv 35** | **Colossus Shatter** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `38 SP` | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Colossus Shatter` (`#415`) | Menembus 50% DEF musuh -> Mengakibatkan Vulnerable. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mercenary ["Mercenary"] --> Current ["Champion (T4)"]
    Current --> Next_Berserker ["Berserker"]
```
