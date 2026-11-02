---
title: Warrior
class_id: 2
tier: 2
branch: Jalur Fisik (Melee / Tank)
level_cap: 30
primary_role: Bruiser & Offense Frontliner
tags:
  - Class_Database
  - Tier_2
  - Fisik
---

# 🛡️ Database Kelas: Warrior
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Prajurit tangguh yang menempuh hidup di garis depan, mengandalkan kekuatan, daya tahan, dan keberanian dalam pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Warrior** |
| **Class ID Database** | `CID: 2` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Fighter` |
| **Promosi Lanjutan** | `Mercenary` |
| **Peran Utama** | `Bruiser & Offense Frontliner` |
| **Pertumbuhan Stat Alami** | `+1.2 STR, +1.0 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **6** | **1** | **2** | **1** | **3** | **5** |
| **Grade Evaluasi** | **Grade B** | **Grade E** | **Grade D** | **Grade E** | **Grade D** | **Grade C** |
| **Growth Rate Alami** | `+1.2/Lv` | `+0.2/Lv` | `+0.4/Lv` | `+0.2/Lv` | `+0.6/Lv` | `+1.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.2 STR, +1.0 VIT`
* **Kurva EXP & Batas Level:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `155` | `Base 50 + (VIT 5 * 15) + (STR 6 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `57` | `Base 20 + (VIT 5 * 5) + (STR 6 * 2)` *(Preserved antar battle)* |
| **ATK** | `13` | `(STR 6 * 2) + (DEX 2 * 0.5)` |
| **DEF** | `15` | `Base 5 + (VIT 5 * 1.5) + (STR 6 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `10` | `Base 5 + (INT 1 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.4%` | `85% + (DEX 2 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.6%` | `2% + (AGI 3 * 0.2%) + (LUK 1 * 0.05%)` |
| **Critical Rate (CRI)** | `3.5%` | `3% + (DEX 2 * 0.2%) + (LUK 1 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.7%` | `(LUK 1 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.2%` | `150% + (STR 6 * 0.3%) + (DEX 2 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.22%` | `3% + (AGI 3 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Sword`, `Sword`, `Axe`
* **Zirah & Pelindung:** `Heavy Armor`, `Basic Clothes`, `Light Shield`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Heavy Impact** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `a.atk * 2.0 - b.def * 0.4` | - | 📜 `Scroll: Heavy Impact` (`#404`) | Tebasan menghujam bumi berdaya rusak masif. |
| **Lv 5** | **War Howl** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `16 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: War Howl` (`#405`) | Raungan tempur: Meningkatkan ATK dan DEF sebesar 15% (3 turn). |
| **Lv 10** | **Whirlwind Sweep** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `22 SP` | Semua Musuh | `a.atk * 1.5 - b.def * 0.4` | - | 📜 `Scroll: Whirlwind Sweep` (`#406`) | Putaran pedang beruntun menghantam seluruh musuh. |
| **Lv 18** | **Shield Breaker** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `20 SP` | 1 Musuh | `a.atk * 1.6 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Shield Breaker` (`#407`) | Menghantam tameng musuh -> Mengakibatkan Vulnerable. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Fighter ["Fighter"] --> Current ["Warrior (T2)"]
    Current --> Next_Mercenary ["Mercenary"]
```
