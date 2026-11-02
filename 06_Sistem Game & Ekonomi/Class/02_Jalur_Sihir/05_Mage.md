---
title: Mage
class_id: 21
tier: 3
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 40
primary_role: Master Elemental Specialist
tags:
  - Class_Database
  - Tier_3
  - Sihir
---

# 🛡️ Database Kelas: Mage
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 3` | **Batas Level:** `Lv. 1 – 40`

Penyihir berpengalaman yang memahami arus mana dan mampu membentuknya menjadi sihir yang jauh lebih kuat dan rumit.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Mage** |
| **Class ID Database** | `CID: 21` |
| **Tier Penguasaan** | `Tier 3` *(Level Cap: Lv. 40)* |
| **Promosi Dari** | `Magician` |
| **Promosi Lanjutan** | `Elementalist - Pyromancer, Elementalist - Hydromancer, Elementalist - Geomancer, Elementalist - Aeromancer, Elementalist - Electromancer, Elementalist - Cryomancer, Elementalist - Ferromancer, Elementalist - Echomancer, Archmage, Dragon Aspect` |
| **Peran Utama** | `Master Elemental Specialist` |
| **Pertumbuhan Stat Alami** | `+1.6 INT, +1.0 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **1** | **8** | **5** | **3** | **3** | **4** |
| **Grade Evaluasi** | **Grade E** | **Grade A** | **Grade C** | **Grade D** | **Grade D** | **Grade C** |
| **Growth Rate Alami** | `+0.2/Lv` | `+1.6/Lv` | `+1.0/Lv` | `+0.6/Lv` | `+0.6/Lv` | `+0.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.6 INT, +1.0 DEX`
* **Kurva EXP & Batas Level:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `115` | `Base 50 + (VIT 4 * 15) + (STR 1 * 5)` |
| **Max MP** | `84` | `Base 20 + (INT 8 * 8)` |
| **Max SP** | `42` | `Base 20 + (VIT 4 * 5) + (STR 1 * 2)` *(Preserved antar battle)* |
| **ATK** | `3` | `(STR 1 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `11` | `Base 5 + (VIT 4 * 1.5) + (STR 1 * 0.5)` |
| **MAT** | `18` | `Base 2 + (INT 8 * 2)` |
| **MDF** | `17` | `Base 5 + (INT 8 * 1.2) + (VIT 4 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.8%` | `2% + (AGI 3 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.3%` | `3% + (DEX 5 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.8%` | `(LUK 3 * 0.15%) + (VIT 4 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.3%` | `150% + (STR 1 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.0%` | `100% + (VIT 4 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.12%` | `VIT 4 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.24%` | `INT 8 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.20%` | `3% + (AGI 3 * 0.04%) + (VIT 4 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Blazing Surge** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `28 MP` | 1 Musuh | `a.mat * 2.6 - b.mdf * 0.2` | Burn (100%) | 📜 `Scroll: Blazing Surge` (`#466`) | Gelombang api membakar musuh -> Mengakibatkan Burn. |
| **Lv 6** | **Permafrost Lance** | `P2: Utility / Buff / Stance` | `Black Magic` / `Ice` | `28 MP` | 1 Musuh | `a.mat * 2.4 - b.mdf * 0.2` | Freeze (100%) | 📜 `Scroll: Permafrost Lance` (`#467`) | Tombak es purba -> Mengakibatkan Freeze (Membeku). |
| **Lv 12** | **Thunderclap Surge** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `28 MP` | 1 Musuh | `a.mat * 2.5 - b.mdf * 0.2` | Paralyze (100%) | 📜 `Scroll: Thunderclap Surge` (`#468`) | Guntur menggelegar -> Mengakibatkan Paralyze. |
| **Lv 22** | **Elemental Storm** | `P4: Breaker / Status Infliction` | `Black Magic` / `Neutral` | `38 MP` | Semua Musuh | `a.mat * 2.2 - b.mdf * 0.2` | - | 📜 `Scroll: Elemental Storm` (`#469`) | Badai multi-elemen menyapu seluruh formasi musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Magician ["Magician"] --> Current ["Mage (T3)"]
    Current --> Next_Elementalist_-_Pyromancer ["Elementalist - Pyromancer"]
    Current --> Next_Elementalist_-_Hydromancer ["Elementalist - Hydromancer"]
    Current --> Next_Elementalist_-_Geomancer ["Elementalist - Geomancer"]
    Current --> Next_Elementalist_-_Aeromancer ["Elementalist - Aeromancer"]
    Current --> Next_Elementalist_-_Electromancer ["Elementalist - Electromancer"]
    Current --> Next_Elementalist_-_Cryomancer ["Elementalist - Cryomancer"]
    Current --> Next_Elementalist_-_Ferromancer ["Elementalist - Ferromancer"]
    Current --> Next_Elementalist_-_Echomancer ["Elementalist - Echomancer"]
    Current --> Next_Archmage ["Archmage"]
    Current --> Next_Dragon_Aspect ["Dragon Aspect"]
```
