---
title: Dragon Aspect
class_id: 38
tier: 5
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 60
primary_role: Primordial Dragon Awakening & Breath Aspect
tags:
  - Class_Database
  - Tier_5
  - Sihir
---

# 🛡️ Database Kelas: Dragon Aspect
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Pengguna kekuatan drakonik yang membangkitkan sifat dan daya naga hingga batas antara manusia dan Nagarasven menjadi samar.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Dragon Aspect** |
| **Class ID Database** | `CID: 38` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Primordial Dragon Awakening & Breath Aspect` |
| **Pertumbuhan Stat Alami** | `+3 INT, +1 STR, +1 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **30** | **68** | **25** | **20** | **24** | **44** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 INT, +1 STR, +1 VIT`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `860` | `Base 50 + (VIT 44 * 15) + (STR 30 * 5)` |
| **Max MP** | `564` | `Base 20 + (INT 68 * 8)` |
| **Max SP** | `300` | `Base 20 + (VIT 44 * 5) + (STR 30 * 2)` *(Preserved antar battle)* |
| **ATK** | `42` | `(STR 30 * 2) + (DEX 25 * 0.5)` |
| **DEF** | `86` | `Base 5 + (VIT 44 * 1.5) + (STR 30 * 0.5)` |
| **MAT** | `138` | `Base 2 + (INT 68 * 2)` |
| **MDF** | `121` | `Base 5 + (INT 68 * 1.2) + (VIT 44 * 0.8)` |
| **Action Speed** | `41` | `Base 5 + (AGI 24 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `90.0%` | `85% + (DEX 25 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `7.8%` | `2% + (AGI 24 * 0.2%) + (LUK 20 * 0.05%)` |
| **Critical Rate (CRI)** | `10.0%` | `3% + (DEX 25 * 0.2%) + (LUK 20 * 0.1%)` |
| **Critical Evasion (CEV)** | `7.4%` | `(LUK 20 * 0.15%) + (VIT 44 * 0.1%)` |
| **Critical Damage (CDMG)** | `164.0%` | `150% + (STR 30 * 0.3%) + (DEX 25 * 0.2%)` |
| **Guard Efficiency (GRD)** | `122.0%` | `100% + (VIT 44 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.32%` | `VIT 44 * 0.03%` |
| **MP Regen / Turn (MRG)** | `2.04%` | `INT 68 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.84%` | `3% + (AGI 24 * 0.04%) + (VIT 44 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Heavy Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Draconic Roar** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `45 MP` | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Burn (100%) | 📜 `Scroll: Draconic Roar` (`#503`) | Raungan naga purba menyemburkan kobaran api -> Burn. |
| **Lv 52** | **Primordial Breath** | `P2: Utility / Buff / Stance` | `Black Magic` / `Electric` | `50 MP` | 1 Musuh | `a.mat * 4.2 - b.mdf * 0.1` | Paralyze (100%) | 📜 `Scroll: Primordial Breath` (`#504`) | Hembusan napas petir naga purba -> Paralyze. |
| **Lv 55** | **Dragon Wings Ward** | `P3: Multi-Target AoE` | `Black Magic` / `None` | `40 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Wings Ward` (`#505`) | Sayap naga memayungi party: Mengurangi seluruh damage -35%. |
| **Lv 58** | **Draconic Awakening** | `P4: Breaker / Status Infliction` | `Black Magic` / `None` | `50 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Draconic Awakening` (`#506`) | Menjelma wujud naga: MAT & ATK +40% selama 3 turn. |
| **Lv 60** | **Breath of the Ancient Dragon** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Fire` | `85 MP` | Semua Musuh | `a.mat * 5.8 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Semburan nafas naga purba melahap alam semesta. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Dragon Aspect (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
