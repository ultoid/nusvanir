---
title: Elementalist - Pyromancer
class_id: 24
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Fire Burst & Burn Specialist
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Pyromancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir unsur api yang membentuk bara, panas, dan ledakan menjadi senjata di medan pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Pyromancer** |
| **Class ID Database** | `CID: 24` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Fire Burst & Burn Specialist` |
| **Pertumbuhan Stat Alami** | `+1.8 INT, +1.2 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **9** | **6** | **3** | **5** | **4** |
| **Grade Evaluasi** | **Grade D** | **Grade A** | **Grade B** | **Grade D** | **Grade C** | **Grade C** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.8/Lv` | `+1.2/Lv` | `+0.6/Lv` | `+1.0/Lv` | `+0.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 INT, +1.2 DEX`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `120` | `Base 50 + (VIT 4 * 15) + (STR 2 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `44` | `Base 20 + (VIT 4 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `5` | `(STR 2 * 2) + (DEX 6 * 0.5)` |
| **DEF** | `12` | `Base 5 + (VIT 4 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `18` | `Base 5 + (INT 9 * 1.2) + (VIT 4 * 0.8)` |
| **Action Speed** | `12` | `Base 5 + (AGI 5 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.2%` | `85% + (DEX 6 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.1%` | `2% + (AGI 5 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.5%` | `3% + (DEX 6 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.8%` | `(LUK 3 * 0.15%) + (VIT 4 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.8%` | `150% + (STR 2 * 0.3%) + (DEX 6 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.0%` | `100% + (VIT 4 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.12%` | `VIT 4 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.28%` | `3% + (AGI 5 * 0.04%) + (VIT 4 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Inferno Pillar** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `45 MP` | Semua Musuh | `a.mat * 2.8 - b.mdf * 0.2` | Burn (100%) | 📜 `Scroll: Inferno Pillar` (`#470`) | Pilar api neraka membakar semua musuh -> Mengakibatkan Burn. |
| **Lv 6** | **Scorching Wave** | `P2: Utility / Buff / Stance` | `Black Magic` / `Fire` | `35 MP` | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | - | 📜 `Scroll: Scorching Wave` (`#471`) | Gelombang panas menyengat langsung membakar titik vital. |
| **Lv 15** | **Flame Shield** | `P3: Multi-Target AoE` | `Black Magic` / `Fire` | `30 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Flame Shield` (`#472`) | Perisai api: Melindungi diri + Membakar musuh yang memukul. |
| **Lv 25** | **Hellfire Flare** | `P4: Breaker / Status Infliction` | `Black Magic` / `Fire` | `55 MP` | 1 Musuh | `a.mat * 4.2 - b.mdf * 0.1` | - | 📜 `Scroll: Hellfire Flare` (`#473`) | Kobaran api neraka terdalam dengan daya musnah absolut. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Pyromancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
