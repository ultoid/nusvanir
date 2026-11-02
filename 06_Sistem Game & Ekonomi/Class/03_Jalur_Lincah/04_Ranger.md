---
title: Ranger
class_id: 42
tier: 3
branch: Jalur Lincah (Ranged / Speed)
level_cap: 40
primary_role: Wilderness Survival & Trap Specialist
tags:
  - Class_Database
  - Tier_3
  - Lincah
---

# 🛡️ Database Kelas: Ranger
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 3` | **Batas Level:** `Lv. 1 – 40`

Pengelana alam liar yang memahami jejak, medan, cuaca, dan kebiasaan makhluk yang menghuni Nusvanir.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Ranger** |
| **Class ID Database** | `CID: 42` |
| **Tier Penguasaan** | `Tier 3` *(Level Cap: Lv. 40)* |
| **Promosi Dari** | `Archer` |
| **Promosi Lanjutan** | `Sniper, Beastmaster` |
| **Peran Utama** | `Wilderness Survival & Trap Specialist` |
| **Pertumbuhan Stat Alami** | `+1.6 DEX, +1.2 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **3** | **1** | **8** | **3** | **6** | **4** |
| **Grade Evaluasi** | **Grade D** | **Grade E** | **Grade A** | **Grade D** | **Grade B** | **Grade C** |
| **Growth Rate Alami** | `+0.6/Lv` | `+0.2/Lv` | `+1.6/Lv` | `+0.6/Lv` | `+1.2/Lv` | `+0.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.6 DEX, +1.2 AGI`
* **Kurva EXP & Batas Level:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `125` | `Base 50 + (VIT 4 * 15) + (STR 3 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `46` | `Base 20 + (VIT 4 * 5) + (STR 3 * 2)` *(Preserved antar battle)* |
| **ATK** | `17` | `(STR 3 * 2) + (DEX 8 * 0.5)` |
| **DEF** | `12` | `Base 5 + (VIT 4 * 1.5) + (STR 3 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `9` | `Base 5 + (INT 1 * 1.2) + (VIT 4 * 0.8)` |
| **Action Speed** | `14` | `Base 5 + (AGI 6 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.6%` | `85% + (DEX 8 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.4%` | `2% + (AGI 6 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.9%` | `3% + (DEX 8 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.8%` | `(LUK 3 * 0.15%) + (VIT 4 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.5%` | `150% + (STR 3 * 0.3%) + (DEX 8 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.0%` | `100% + (VIT 4 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.12%` | `VIT 4 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.32%` | `3% + (AGI 6 * 0.04%) + (VIT 4 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Bow`, `Crossbow`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Hawkeye Precision** | `P1: Single Target Finisher` | `Skill` / `None` | `18 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Hawkeye Precision` (`#552`) | Presisi mata elang: Critical Damage +30% & AGI +20%. |
| **Lv 6** | **Armor-Piercer Shot** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `26 SP` | 1 Musuh | `a.atk * 2.6 - b.def * 0.15` | - | 📜 `Scroll: Armor-Piercer Shot` (`#553`) | Tembakan peremuk zirah mengabaikan 40% DEF lawan. |
| **Lv 12** | **Snare Trap** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `24 SP` | Semua Musuh | `a.atk * 1.5 - b.def * 0.3` | Slow (100%) | 📜 `Scroll: Snare Trap` (`#554`) | Memasang jerat kawat -> Mengakibatkan Slow ke semua musuh. |
| **Lv 22** | **Arrow Rain Tempest** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `30 SP` | Semua Musuh | `a.atk * 1.8 - b.def * 0.3` | - | 📜 `Scroll: Arrow Rain Tempest` (`#555`) | Badai panah lebat menekan seluruh barisan lawan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Archer ["Archer"] --> Current ["Ranger (T3)"]
    Current --> Next_Sniper ["Sniper"]
    Current --> Next_Beastmaster ["Beastmaster"]
```
