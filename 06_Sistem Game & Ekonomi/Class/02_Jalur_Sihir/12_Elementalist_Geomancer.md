---
title: Elementalist - Geomancer
class_id: 26
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Earth Barrier & Fortification Caster
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Geomancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir unsur bumi yang memanggil batu, tanah, dan kekuatan daratan untuk melindungi atau menghancurkan.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Geomancer** |
| **Class ID Database** | `CID: 26` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Earth Barrier & Fortification Caster` |
| **Pertumbuhan Stat Alami** | `+1.6 INT, +1.6 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **5** | **8** | **4** | **3** | **2** | **8** |
| **Grade Evaluasi** | **Grade C** | **Grade A** | **Grade C** | **Grade D** | **Grade D** | **Grade A** |
| **Growth Rate Alami** | `+1.0/Lv` | `+1.6/Lv` | `+0.8/Lv` | `+0.6/Lv` | `+0.4/Lv` | `+1.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.6 INT, +1.6 VIT`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `195` | `Base 50 + (VIT 8 * 15) + (STR 5 * 5)` |
| **Max MP** | `84` | `Base 20 + (INT 8 * 8)` |
| **Max SP** | `70` | `Base 20 + (VIT 8 * 5) + (STR 5 * 2)` *(Preserved antar battle)* |
| **ATK** | `7` | `(STR 5 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `19` | `Base 5 + (VIT 8 * 1.5) + (STR 5 * 0.5)` |
| **MAT** | `18` | `Base 2 + (INT 8 * 2)` |
| **MDF** | `20` | `Base 5 + (INT 8 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.5%` | `2% + (AGI 2 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.1%` | `3% + (DEX 4 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.2%` | `(LUK 3 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.3%` | `150% + (STR 5 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.24%` | `INT 8 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.24%` | `3% + (AGI 2 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Earth Shatter** | `P1: Single Target Finisher` | `Black Magic` / `Earth` | `42 MP` | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | Stun (100%) | 📜 `Scroll: Earth Shatter` (`#478`) | Batu karang menghujam musuh -> Mengakibatkan Stun. |
| **Lv 6** | **Stone Spire** | `P2: Utility / Buff / Stance` | `Black Magic` / `Earth` | `35 MP` | 1 Musuh | `a.mat * 2.8 - b.mdf * 0.05` | - | 📜 `Scroll: Stone Spire` (`#479`) | Menombak tanah menembus 40% pertahanan sihir musuh. |
| **Lv 15** | **Granite Wall** | `P3: Multi-Target AoE` | `Black Magic` / `Earth` | `30 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Granite Wall` (`#480`) | Dinding granit: Meningkatkan DEF dan MDF seluruh party +35%. |
| **Lv 25** | **Cataclysm Quake** | `P4: Breaker / Status Infliction` | `Black Magic` / `Earth` | `55 MP` | Semua Musuh | `a.mat * 3.6 - b.mdf * 0.1` | - | 📜 `Scroll: Cataclysm Quake` (`#481`) | Gempa bumi tektonik dahsyat meremukkan seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Geomancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
