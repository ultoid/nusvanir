---
title: Magician
class_id: 18
tier: 2
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 30
primary_role: Multi-Elemental Caster
tags:
  - Class_Database
  - Tier_2
  - Sihir
---

# 🛡️ Database Kelas: Magician
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Penyihir terlatih yang mengubah pengetahuan arcane menjadi mantra untuk menyerang, bertahan, atau mengendalikan keadaan.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Magician** |
| **Class ID Database** | `CID: 18` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Apprentice` |
| **Promosi Lanjutan** | `Mage` |
| **Peran Utama** | `Multi-Elemental Caster` |
| **Pertumbuhan Stat Alami** | `+2 INT, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **2** | **18** | **10** | **6** | **6** | **5** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +1 DEX`
* **Kurva EXP Kelas:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `135` | `Base 50 + (VIT 5 * 15) + (STR 2 * 5)` |
| **Max MP** | `164` | `Base 20 + (INT 18 * 8)` |
| **Max SP** | `49` | `Base 20 + (VIT 5 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `7` | `(STR 2 * 2) + (DEX 10 * 0.5)` |
| **DEF** | `13` | `Base 5 + (VIT 5 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `38` | `Base 2 + (INT 18 * 2)` |
| **MDF** | `30` | `Base 5 + (INT 18 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `14` | `Base 5 + (AGI 6 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `87.0%` | `85% + (DEX 10 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.5%` | `2% + (AGI 6 * 0.2%) + (LUK 6 * 0.05%)` |
| **Critical Rate (CRI)** | `5.6%` | `3% + (DEX 10 * 0.2%) + (LUK 6 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.4%` | `(LUK 6 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.6%` | `150% + (STR 2 * 0.3%) + (DEX 10 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.54%` | `INT 18 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.34%` | `3% + (AGI 6 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 12** | **Flame Burst** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `14 MP` | 1 Musuh | `a.mat * 2.0 - b.mdf * 0.3` | Burn (100%) | 📜 `Scroll: Flame Burst` (`#462`) | Ledakan bola api berkobar -> Mengakibatkan Burn. |
| **Lv 15** | **Glacial Spike** | `P2: Utility / Buff / Stance` | `Black Magic` / `Ice` | `14 MP` | 1 Musuh | `a.mat * 1.9 - b.mdf * 0.3` | Slow (100%) | 📜 `Scroll: Glacial Spike` (`#463`) | Tombak kristal es tajam -> Mengakibatkan Slow. |
| **Lv 18** | **Lightning Bolt** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `14 MP` | 1 Musuh | `a.mat * 2.0 - b.mdf * 0.3` | Paralyze (100%) | 📜 `Scroll: Lightning Bolt` (`#464`) | Sambaran petir kilat -> Mengakibatkan Paralyze. |
| **Lv 22** | **Aether Ward** | `P4: Breaker / Status Infliction` | `Black Magic` / `None` | `20 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Aether Ward` (`#465`) | Dinding eter: Menyerap 30% damage dialihkan memotong MP. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Apprentice ["Apprentice"] --> Current ["Magician (T2)"]
    Current --> Next_Mage ["Mage"]
```
