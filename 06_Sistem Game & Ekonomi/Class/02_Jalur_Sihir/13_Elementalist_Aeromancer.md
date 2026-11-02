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
| **Pertumbuhan Stat Alami** | `+1.8 INT, +1.6 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **9** | **5** | **3** | **8** | **3** |
| **Grade Evaluasi** | **Grade D** | **Grade A** | **Grade C** | **Grade D** | **Grade A** | **Grade D** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.8/Lv` | `+1.0/Lv` | `+0.6/Lv` | `+1.6/Lv` | `+0.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 INT, +1.6 AGI`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `105` | `Base 50 + (VIT 3 * 15) + (STR 2 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `39` | `Base 20 + (VIT 3 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `4` | `(STR 2 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `10` | `Base 5 + (VIT 3 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `17` | `Base 5 + (INT 9 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `17` | `Base 5 + (AGI 8 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.8%` | `2% + (AGI 8 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.3%` | `3% + (DEX 5 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.8%` | `(LUK 3 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.6%` | `150% + (STR 2 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.38%` | `3% + (AGI 8 * 0.04%) + (VIT 3 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Gale Tempest** | `P1: Single Target Finisher` | `Black Magic` / `Air` | `42 MP` | Semua Musuh | `a.mat * 2.6 - b.mdf * 0.2` | Slow (100%) | 📜 `Scroll: Gale Tempest` (`#482`) | Puting beliung menghantam musuh -> Mengakibatkan Slow. |
| **Lv 6** | **Zephyr Slice** | `P2: Utility / Buff / Stance` | `Black Magic` / `Air` | `32 MP` | 1 Musuh | `a.mat * 3.0 - b.mdf * 0.15` | - | 📜 `Scroll: Zephyr Slice` (`#483`) | Bilah angin berkecepatan suara membelah musuh. |
| **Lv 15** | **Tailwind Aura** | `P3: Multi-Target AoE` | `Black Magic` / `Air` | `28 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Tailwind Aura` (`#484`) | Aura angin buritan: Meningkatkan AGI dan Evasion party +30%. |
| **Lv 25** | **Cyclone Cataclysm** | `P4: Breaker / Status Infliction` | `Black Magic` / `Air` | `55 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Cyclone Cataclysm` (`#485`) | Topan badai raksasa menghisap dan meluluhlantakkan musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Aeromancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
