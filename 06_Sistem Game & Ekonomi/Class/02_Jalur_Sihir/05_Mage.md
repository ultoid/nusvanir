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
| **Pertumbuhan Stat Alami** | `+2 INT, +1 DEX, +1 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **4** | **36** | **18** | **10** | **12** | **12** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +1 DEX, +1 VIT`
* **Kurva EXP Kelas:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `250` | `Base 50 + (VIT 12 * 15) + (STR 4 * 5)` |
| **Max MP** | `308` | `Base 20 + (INT 36 * 8)` |
| **Max SP** | `88` | `Base 20 + (VIT 12 * 5) + (STR 4 * 2)` *(Preserved antar battle)* |
| **ATK** | `13` | `(STR 4 * 2) + (DEX 18 * 0.5)` |
| **DEF** | `25` | `Base 5 + (VIT 12 * 1.5) + (STR 4 * 0.5)` |
| **MAT** | `74` | `Base 2 + (INT 36 * 2)` |
| **MDF** | `57` | `Base 5 + (INT 36 * 1.2) + (VIT 12 * 0.8)` |
| **Action Speed** | `23` | `Base 5 + (AGI 12 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `88.6%` | `85% + (DEX 18 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.9%` | `2% + (AGI 12 * 0.2%) + (LUK 10 * 0.05%)` |
| **Critical Rate (CRI)** | `7.6%` | `3% + (DEX 18 * 0.2%) + (LUK 10 * 0.1%)` |
| **Critical Evasion (CEV)** | `2.7%` | `(LUK 10 * 0.15%) + (VIT 12 * 0.1%)` |
| **Critical Damage (CDMG)** | `154.8%` | `150% + (STR 4 * 0.3%) + (DEX 18 * 0.2%)` |
| **Guard Efficiency (GRD)** | `106.0%` | `100% + (VIT 12 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.36%` | `VIT 12 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.08%` | `INT 36 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.72%` | `3% + (AGI 12 * 0.04%) + (VIT 12 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 25** | **Blazing Surge** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `28 MP` | 1 Musuh | `a.mat * 2.6 - b.mdf * 0.2` | Burn (100%) | 📜 `Scroll: Blazing Surge` (`#466`) | Gelombang api membakar musuh -> Mengakibatkan Burn. |
| **Lv 28** | **Permafrost Lance** | `P2: Utility / Buff / Stance` | `Black Magic` / `Ice` | `28 MP` | 1 Musuh | `a.mat * 2.4 - b.mdf * 0.2` | Freeze (100%) | 📜 `Scroll: Permafrost Lance` (`#467`) | Tombak es purba -> Mengakibatkan Freeze (Membeku). |
| **Lv 30** | **Thunderclap Surge** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `28 MP` | 1 Musuh | `a.mat * 2.5 - b.mdf * 0.2` | Paralyze (100%) | 📜 `Scroll: Thunderclap Surge` (`#468`) | Guntur menggelegar -> Mengakibatkan Paralyze. |
| **Lv 35** | **Elemental Storm** | `P4: Breaker / Status Infliction` | `Black Magic` / `Neutral` | `38 MP` | Semua Musuh | `a.mat * 2.2 - b.mdf * 0.2` | - | 📜 `Scroll: Elemental Storm` (`#469`) | Badai multi-elemen menyapu seluruh formasi musuh. |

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
