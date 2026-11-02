---
title: Elementalist - Electromancer
class_id: 28
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Lightning Shock & Voltage Burst Caster
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Electromancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir unsur petir yang menyalurkan kilat dan muatan listrik menjadi serangan cepat dan berbahaya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Electromancer** |
| **Class ID Database** | `CID: 28` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Lightning Shock & Voltage Burst Caster` |
| **Pertumbuhan Stat Alami** | `+1.8 INT, +1.4 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **9** | **7** | **4** | **5** | **3** |
| **Grade Evaluasi** | **Grade D** | **Grade A** | **Grade B** | **Grade C** | **Grade C** | **Grade D** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.8/Lv` | `+1.4/Lv` | `+0.8/Lv` | `+1.0/Lv` | `+0.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 INT, +1.4 DEX`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `105` | `Base 50 + (VIT 3 * 15) + (STR 2 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `39` | `Base 20 + (VIT 3 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `5` | `(STR 2 * 2) + (DEX 7 * 0.5)` |
| **DEF** | `10` | `Base 5 + (VIT 3 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `17` | `Base 5 + (INT 9 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `12` | `Base 5 + (AGI 5 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.4%` | `85% + (DEX 7 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.2%` | `2% + (AGI 5 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.8%` | `3% + (DEX 7 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 4 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.0%` | `150% + (STR 2 * 0.3%) + (DEX 7 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.26%` | `3% + (AGI 5 * 0.04%) + (VIT 3 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Heaven's Fulmination** | `P1: Single Target Finisher` | `Black Magic` / `Electric` | `45 MP` | Semua Musuh | `a.mat * 2.7 - b.mdf * 0.2` | Paralyze (100%) | 📜 `Scroll: Heaven's Fulmination` (`#486`) | Badai kilat langit menyengat seluruh musuh -> Paralyze. |
| **Lv 6** | **Thunder Spear** | `P2: Utility / Buff / Stance` | `Black Magic` / `Electric` | `34 MP` | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | Paralyze (100%) | 📜 `Scroll: Thunder Spear` (`#487`) | Tombak petir menembus musuh -> Mengakibatkan Paralyze. |
| **Lv 15** | **Voltage Arc** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `30 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Voltage Arc` (`#488`) | Medan tegangan tinggi: Kecepatan casting dan AGI +35%. |
| **Lv 25** | **Judgement Storm** | `P4: Breaker / Status Infliction` | `Black Magic` / `Electric` | `55 MP` | Semua Musuh | `a.mat * 4.0 - b.mdf * 0.1` | - | 📜 `Scroll: Judgement Storm` (`#489`) | Badai petir penghakiman meratakan medan laga. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Electromancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
