---
title: Necromancer
class_id: 33
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Undead Commander & Corpse Explosion Necromancer
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Necromancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir kematian yang mempelajari jiwa, jasad, dan ikatan antara kehidupan serta dunia setelah kematian.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Necromancer** |
| **Class ID Database** | `CID: 33` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Cultist` |
| **Promosi Lanjutan** | `Warlock` |
| **Peran Utama** | `Undead Commander & Corpse Explosion Necromancer` |
| **Pertumbuhan Stat Alami** | `+2 INT, +2 LUK, +1 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **8** | **56** | **22** | **32** | **16** | **24** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +2 LUK, +1 VIT`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `450` | `Base 50 + (VIT 24 * 15) + (STR 8 * 5)` |
| **Max MP** | `468` | `Base 20 + (INT 56 * 8)` |
| **Max SP** | `156` | `Base 20 + (VIT 24 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `19` | `(STR 8 * 2) + (DEX 22 * 0.5)` |
| **DEF** | `45` | `Base 5 + (VIT 24 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `114` | `Base 2 + (INT 56 * 2)` |
| **MDF** | `91` | `Base 5 + (INT 56 * 1.2) + (VIT 24 * 0.8)` |
| **Action Speed** | `29` | `Base 5 + (AGI 16 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.4%` | `85% + (DEX 22 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `6.8%` | `2% + (AGI 16 * 0.2%) + (LUK 32 * 0.05%)` |
| **Critical Rate (CRI)** | `10.6%` | `3% + (DEX 22 * 0.2%) + (LUK 32 * 0.1%)` |
| **Critical Evasion (CEV)** | `7.2%` | `(LUK 32 * 0.15%) + (VIT 24 * 0.1%)` |
| **Critical Damage (CDMG)** | `156.8%` | `150% + (STR 8 * 0.3%) + (DEX 22 * 0.2%)` |
| **Guard Efficiency (GRD)** | `112.0%` | `100% + (VIT 24 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.72%` | `VIT 24 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.68%` | `INT 56 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.12%` | `3% + (AGI 16 * 0.04%) + (VIT 24 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 32** | **Malice Affliction** | `P1: Single Target Finisher` | `Black Magic` / `Dark` | `36 MP` | Semua Musuh | `a.mat * 2.4 - b.mdf * 0.2` | Curse (100%) | 📜 `Scroll: Malice Affliction` (`#538`) | Kutukan massal -> Mengakibatkan Curse ke seluruh musuh! |
| **Lv 35** | **Abyssal Harvest** | `P2: Utility / Buff / Stance` | `Black Magic` / `Dark` | `40 MP` | 1 Musuh | `a.mat * 3.4 - b.mdf * 0.1` | - | 📜 `Scroll: Abyssal Harvest` (`#539`) | Memanen nyawa musuh dengan lifesteal dahsyat. |
| **Lv 38** | **Blood Pact: Commander** | `P3: Multi-Target AoE` | `Summon` / `Dark` | `40 MP, 20% HP` | 1 Musuh | `a.mat * 3.5 - b.mdf * 0.1` | - | 📜 `Scroll: Blood Pact: Commander` (`#540`) | Pakta darah: Korbankan 20% HP memanggil Jenderal Iblis. |
| **Lv 42** | **Corpse Explosion** | `P4: Breaker / Status Infliction` | `Black Magic` / `Dark` | `45 MP` | Semua Musuh | `a.mat * 3.0 - b.mdf * 0.1` | - | 📜 `Scroll: Corpse Explosion` (`#541`) | Meledakkan energi mayat menghancurkan formasi lawan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Cultist ["Cultist"] --> Current ["Necromancer (T4)"]
    Current --> Next_Warlock ["Warlock"]
```
