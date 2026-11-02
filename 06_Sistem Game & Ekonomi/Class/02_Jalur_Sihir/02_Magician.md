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
| **Pertumbuhan Stat Alami** | `+1.2 INT, +0.8 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **1** | **6** | **4** | **3** | **2** | **2** |
| **Grade Evaluasi** | **Grade E** | **Grade B** | **Grade C** | **Grade D** | **Grade D** | **Grade D** |
| **Growth Rate Alami** | `+0.2/Lv` | `+1.2/Lv` | `+0.8/Lv` | `+0.6/Lv` | `+0.4/Lv` | `+0.4/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.2 INT, +0.8 DEX`
* **Kurva EXP & Batas Level:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `85` | `Base 50 + (VIT 2 * 15) + (STR 1 * 5)` |
| **Max MP** | `68` | `Base 20 + (INT 6 * 8)` |
| **Max SP** | `32` | `Base 20 + (VIT 2 * 5) + (STR 1 * 2)` *(Preserved antar battle)* |
| **ATK** | `3` | `(STR 1 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `8` | `Base 5 + (VIT 2 * 1.5) + (STR 1 * 0.5)` |
| **MAT** | `14` | `Base 2 + (INT 6 * 2)` |
| **MDF** | `13` | `Base 5 + (INT 6 * 1.2) + (VIT 2 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.5%` | `2% + (AGI 2 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.1%` | `3% + (DEX 4 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.6%` | `(LUK 3 * 0.15%) + (VIT 2 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.1%` | `150% + (STR 1 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.0%` | `100% + (VIT 2 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.06%` | `VIT 2 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.18%` | `INT 6 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.12%` | `3% + (AGI 2 * 0.04%) + (VIT 2 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Flame Burst** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `14 MP` | 1 Musuh | `a.mat * 2.0 - b.mdf * 0.3` | Burn (100%) | 📜 `Scroll: Flame Burst` (`#462`) | Ledakan bola api berkobar -> Mengakibatkan Burn. |
| **Lv 5** | **Glacial Spike** | `P2: Utility / Buff / Stance` | `Black Magic` / `Ice` | `14 MP` | 1 Musuh | `a.mat * 1.9 - b.mdf * 0.3` | Slow (100%) | 📜 `Scroll: Glacial Spike` (`#463`) | Tombak kristal es tajam -> Mengakibatkan Slow. |
| **Lv 10** | **Lightning Bolt** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `14 MP` | 1 Musuh | `a.mat * 2.0 - b.mdf * 0.3` | Paralyze (100%) | 📜 `Scroll: Lightning Bolt` (`#464`) | Sambaran petir kilat -> Mengakibatkan Paralyze. |
| **Lv 18** | **Aether Ward** | `P4: Breaker / Status Infliction` | `Black Magic` / `None` | `20 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Aether Ward` (`#465`) | Dinding eter: Menyerap 30% damage dialihkan memotong MP. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Apprentice ["Apprentice"] --> Current ["Magician (T2)"]
    Current --> Next_Mage ["Mage"]
```
