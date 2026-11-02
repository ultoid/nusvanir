---
title: Elementalist - Echomancer
class_id: 31
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Sonic Vibration & Silence Disruption Caster
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Echomancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir gema yang menjadikan suara, resonansi, dan getaran sebagai medium untuk sihir yang tidak biasa.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Echomancer** |
| **Class ID Database** | `CID: 31` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Sonic Vibration & Silence Disruption Caster` |
| **Pertumbuhan Stat Alami** | `+1.8 INT, +1.2 DEX, +1.2 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **9** | **6** | **4** | **6** | **3** |
| **Grade Evaluasi** | **Grade D** | **Grade A** | **Grade B** | **Grade C** | **Grade B** | **Grade D** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.8/Lv` | `+1.2/Lv` | `+0.8/Lv` | `+1.2/Lv` | `+0.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 INT, +1.2 DEX, +1.2 AGI`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `105` | `Base 50 + (VIT 3 * 15) + (STR 2 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `39` | `Base 20 + (VIT 3 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `5` | `(STR 2 * 2) + (DEX 6 * 0.5)` |
| **DEF** | `10` | `Base 5 + (VIT 3 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `17` | `Base 5 + (INT 9 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `14` | `Base 5 + (AGI 6 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.2%` | `85% + (DEX 6 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.4%` | `2% + (AGI 6 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.6%` | `3% + (DEX 6 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 4 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.8%` | `150% + (STR 2 * 0.3%) + (DEX 6 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.30%` | `3% + (AGI 6 * 0.04%) + (VIT 3 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Ultrasonic Pulse** | `P1: Single Target Finisher` | `Black Magic` / `Sound` | `40 MP` | Semua Musuh | `a.mat * 2.5 - b.mdf * 0.2` | Silence (100%) | 📜 `Scroll: Ultrasonic Pulse` (`#498`) | Gelombang ultrasonik memekakkan telinga -> Silence. |
| **Lv 6** | **Sonic Screech** | `P2: Utility / Buff / Stance` | `Black Magic` / `Sound` | `32 MP` | 1 Musuh | `a.mat * 3.0 - b.mdf * 0.1` | Confuse (100%) | 📜 `Scroll: Sonic Screech` (`#499`) | Jeritan sonik menusuk gendang telinga -> Confuse. |
| **Lv 15** | **Infrasonic Mute** | `P3: Multi-Target AoE` | `Black Magic` / `Sound` | `28 MP` | 1 Musuh | *Non-Damage / Buff* | Silence (100%) | 📜 `Scroll: Infrasonic Mute` (`#500`) | Getaran infrasonik mematikan mantra -> Mengakibatkan Silence. |
| **Lv 25** | **Vibrational Burst** | `P4: Breaker / Status Infliction` | `Black Magic` / `Sound` | `55 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Vibrational Burst` (`#501`) | Ledakan resonansi getaran memecahkan organ dalam lawan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Echomancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
