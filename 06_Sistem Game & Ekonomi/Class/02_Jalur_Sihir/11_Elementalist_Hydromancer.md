---
title: Elementalist - Hydromancer
class_id: 25
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Water Control & Sustain Caster
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Hydromancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir unsur air yang menguasai aliran, tekanan, dan sifat pemulihan dari kekuatan Tirta.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Hydromancer** |
| **Class ID Database** | `CID: 25` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Water Control & Sustain Caster` |
| **Pertumbuhan Stat Alami** | `+1.8 INT, +1.4 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **9** | **5** | **4** | **3** | **7** |
| **Grade Evaluasi** | **Grade D** | **Grade A** | **Grade C** | **Grade C** | **Grade D** | **Grade B** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.8/Lv` | `+1.0/Lv` | `+0.8/Lv` | `+0.6/Lv` | `+1.4/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 INT, +1.4 VIT`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `165` | `Base 50 + (VIT 7 * 15) + (STR 2 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `59` | `Base 20 + (VIT 7 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `4` | `(STR 2 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `16` | `Base 5 + (VIT 7 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `20` | `Base 5 + (INT 9 * 1.2) + (VIT 7 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.8%` | `2% + (AGI 3 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.4%` | `3% + (DEX 5 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.3%` | `(LUK 4 * 0.15%) + (VIT 7 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.6%` | `150% + (STR 2 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.5%` | `100% + (VIT 7 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.21%` | `VIT 7 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.26%` | `3% + (AGI 3 * 0.04%) + (VIT 7 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Tidal Torrent** | `P1: Single Target Finisher` | `Black Magic` / `Water` | `42 MP` | Semua Musuh | `a.mat * 2.6 - b.mdf * 0.2` | - | 📜 `Scroll: Tidal Torrent` (`#474`) | Banjir bandang ombak laut menghantam seluruh musuh. |
| **Lv 6** | **Aqua Jet** | `P2: Utility / Buff / Stance` | `Black Magic` / `Water` | `32 MP` | 1 Musuh | `a.mat * 3.0 - b.mdf * 0.2` | - | 📜 `Scroll: Aqua Jet` (`#475`) | Semburan air bertekanan tinggi menembus 25% MDF. |
| **Lv 15** | **Cleansing Mist** | `P3: Multi-Target AoE` | `White Magic` / `Water` | `35 MP` | Semua Kawan | `a.mat * 1.5 + 100` | - | 📜 `Scroll: Cleansing Mist` (`#476`) | Kabut murni: Menyembuhkan party dan membersihkan debuff. |
| **Lv 25** | **Abyssal Deluge** | `P4: Breaker / Status Infliction` | `Black Magic` / `Water` | `55 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Abyssal Deluge` (`#477`) | Air bah samudra purba menenggelamkan seisi ruangan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Hydromancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
