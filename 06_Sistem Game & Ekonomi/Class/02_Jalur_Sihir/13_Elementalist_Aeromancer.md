---
title: Elementalist - Aeromancer
class_id: 27
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Wind Mobility & Swift Gale Caster
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Aeromancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir unsur angin yang memanfaatkan arus udara, kecepatan, dan tekanan untuk mengubah jalannya pertempuran.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Aeromancer** |
| **Class ID Database** | `CID: 27` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Wind Mobility & Swift Gale Caster` |
| **Pertumbuhan Stat Alami** | `+3 INT, +2 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **8** | **56** | **25** | **16** | **36** | **20** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 INT, +2 AGI`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `390` | `Base 50 + (VIT 20 * 15) + (STR 8 * 5)` |
| **Max MP** | `468` | `Base 20 + (INT 56 * 8)` |
| **Max SP** | `136` | `Base 20 + (VIT 20 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `20` | `(STR 8 * 2) + (DEX 25 * 0.5)` |
| **DEF** | `39` | `Base 5 + (VIT 20 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `114` | `Base 2 + (INT 56 * 2)` |
| **MDF** | `88` | `Base 5 + (INT 56 * 1.2) + (VIT 20 * 0.8)` |
| **Action Speed** | `59` | `Base 5 + (AGI 36 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `90.0%` | `85% + (DEX 25 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `10.0%` | `2% + (AGI 36 * 0.2%) + (LUK 16 * 0.05%)` |
| **Critical Rate (CRI)** | `9.6%` | `3% + (DEX 25 * 0.2%) + (LUK 16 * 0.1%)` |
| **Critical Evasion (CEV)** | `4.4%` | `(LUK 16 * 0.15%) + (VIT 20 * 0.1%)` |
| **Critical Damage (CDMG)** | `157.4%` | `150% + (STR 8 * 0.3%) + (DEX 25 * 0.2%)` |
| **Guard Efficiency (GRD)** | `110.0%` | `100% + (VIT 20 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.60%` | `VIT 20 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.68%` | `INT 56 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.84%` | `3% + (AGI 36 * 0.04%) + (VIT 20 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 40** | **Gale Tempest** | `P1: Single Target Finisher` | `Black Magic` / `Air` | `42 MP` | Semua Musuh | `a.mat * 2.6 - b.mdf * 0.2` | Slow (100%) | 📜 `Scroll: Gale Tempest` (`#482`) | Puting beliung menghantam musuh -> Mengakibatkan Slow. |
| **Lv 42** | **Zephyr Slice** | `P2: Utility / Buff / Stance` | `Black Magic` / `Air` | `32 MP` | 1 Musuh | `a.mat * 3.0 - b.mdf * 0.15` | - | 📜 `Scroll: Zephyr Slice` (`#483`) | Bilah angin berkecepatan suara membelah musuh. |
| **Lv 45** | **Tailwind Aura** | `P3: Multi-Target AoE` | `Black Magic` / `Air` | `28 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Tailwind Aura` (`#484`) | Aura angin buritan: Meningkatkan AGI dan Evasion party +30%. |
| **Lv 48** | **Cyclone Cataclysm** | `P4: Breaker / Status Infliction` | `Black Magic` / `Air` | `55 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Cyclone Cataclysm` (`#485`) | Topan badai raksasa menghisap dan meluluhlantakkan musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Aeromancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
