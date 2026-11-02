---
title: Shaman
class_id: 37
tier: 5
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 60
primary_role: Ancestral Totem & Primal Spirit Shaman
tags:
  - Class_Database
  - Tier_5
  - Sihir
---

# 🛡️ Database Kelas: Shaman
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Penuntun roh yang berhubungan dengan leluhur, alam, dan makhluk gaib melalui ritual serta tradisi kuno.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Shaman** |
| **Class ID Database** | `CID: 37` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Cleric` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Ancestral Totem & Primal Spirit Shaman` |
| **Pertumbuhan Stat Alami** | `+1.8 INT, +1.6 VIT, +1.4 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **4** | **9** | **5** | **7** | **3** | **8** |
| **Grade Evaluasi** | **Grade C** | **Grade A** | **Grade C** | **Grade B** | **Grade D** | **Grade A** |
| **Growth Rate Alami** | `+0.8/Lv` | `+1.8/Lv` | `+1.0/Lv` | `+1.4/Lv` | `+0.6/Lv` | `+1.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 INT, +1.6 VIT, +1.4 LUK`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `190` | `Base 50 + (VIT 8 * 15) + (STR 4 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `68` | `Base 20 + (VIT 8 * 5) + (STR 4 * 2)` *(Preserved antar battle)* |
| **ATK** | `6` | `(STR 4 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `19` | `Base 5 + (VIT 8 * 1.5) + (STR 4 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `21` | `Base 5 + (INT 9 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.0%` | `2% + (AGI 3 * 0.2%) + (LUK 7 * 0.05%)` |
| **Critical Rate (CRI)** | `4.7%` | `3% + (DEX 5 * 0.2%) + (LUK 7 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.9%` | `(LUK 7 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.2%` | `150% + (STR 4 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.28%` | `3% + (AGI 3 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Rune`, `Staff`
* **Zirah & Pelindung:** `Heavy Armor`, `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Totem of Healing** | `P1: Single Target Finisher` | `White Magic` / `Earth` | `45 MP` | Semua Kawan | `a.mat * 2.5 + 150` | - | 📜 `Scroll: Totem of Healing` (`#526`) | Menancapkan totem pemulihan alam untuk party. |
| **Lv 8** | **Ancestral Spirit Ward** | `P2: Utility / Buff / Stance` | `White Magic` / `Earth` | `40 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Ancestral Spirit Ward` (`#527`) | Perlindungan arwah leluhur: Menolak 1 serangan fatal. |
| **Lv 20** | **Totemic Communion of Ancestors** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Holy` | `85 MP` | Semua Kawan | `a.mat * 4.5 + 400` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Komuni arwah suci memberkati seisi party. |
| **Lv 32** | **Nature's Wrath Shock** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `50 MP` | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Paralyze (100%) | 📜 `Scroll: Nature's Wrath Shock` (`#528`) | Kemarahan alam menyengat musuh -> Paralyze. |
| **Lv 45** | **Blood Transfusion** | `P4: Breaker / Status Infliction` | `White Magic` / `None` | `35 MP` | 1 Kawan | `a.mat * 3.5 + 200` | - | 📜 `Scroll: Blood Transfusion` (`#529`) | Mentransfer daya hidup menyembuhkan luka berat kawan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Cleric ["Cleric"] --> Current ["Shaman (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
