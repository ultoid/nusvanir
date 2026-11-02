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
| **Pertumbuhan Stat Alami** | `+2 INT, +2 VIT, +1 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **14** | **54** | **18** | **14** | **16** | **42** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +2 VIT, +1 STR`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `750` | `Base 50 + (VIT 42 * 15) + (STR 14 * 5)` |
| **Max MP** | `452` | `Base 20 + (INT 54 * 8)` |
| **Max SP** | `258` | `Base 20 + (VIT 42 * 5) + (STR 14 * 2)` *(Preserved antar battle)* |
| **ATK** | `23` | `(STR 14 * 2) + (DEX 18 * 0.5)` |
| **DEF** | `75` | `Base 5 + (VIT 42 * 1.5) + (STR 14 * 0.5)` |
| **MAT** | `110` | `Base 2 + (INT 54 * 2)` |
| **MDF** | `102` | `Base 5 + (INT 54 * 1.2) + (VIT 42 * 0.8)` |
| **Action Speed** | `29` | `Base 5 + (AGI 16 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `88.6%` | `85% + (DEX 18 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `5.9%` | `2% + (AGI 16 * 0.2%) + (LUK 14 * 0.05%)` |
| **Critical Rate (CRI)** | `8.0%` | `3% + (DEX 18 * 0.2%) + (LUK 14 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.3%` | `(LUK 14 * 0.15%) + (VIT 42 * 0.1%)` |
| **Critical Damage (CDMG)** | `157.8%` | `150% + (STR 14 * 0.3%) + (DEX 18 * 0.2%)` |
| **Guard Efficiency (GRD)** | `121.0%` | `100% + (VIT 42 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.26%` | `VIT 42 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.62%` | `INT 54 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.48%` | `3% + (AGI 16 * 0.04%) + (VIT 42 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 40** | **Earth Shatter** | `P1: Single Target Finisher` | `Black Magic` / `Earth` | `42 MP` | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | Stun (100%) | 📜 `Scroll: Earth Shatter` (`#478`) | Batu karang menghujam musuh -> Mengakibatkan Stun. |
| **Lv 42** | **Stone Spire** | `P2: Utility / Buff / Stance` | `Black Magic` / `Earth` | `35 MP` | 1 Musuh | `a.mat * 2.8 - b.mdf * 0.05` | - | 📜 `Scroll: Stone Spire` (`#479`) | Menombak tanah menembus 40% pertahanan sihir musuh. |
| **Lv 45** | **Granite Wall** | `P3: Multi-Target AoE` | `Black Magic` / `Earth` | `30 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Granite Wall` (`#480`) | Dinding granit: Meningkatkan DEF dan MDF seluruh party +35%. |
| **Lv 48** | **Cataclysm Quake** | `P4: Breaker / Status Infliction` | `Black Magic` / `Earth` | `55 MP` | Semua Musuh | `a.mat * 3.6 - b.mdf * 0.1` | - | 📜 `Scroll: Cataclysm Quake` (`#481`) | Gempa bumi tektonik dahsyat meremukkan seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Geomancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
