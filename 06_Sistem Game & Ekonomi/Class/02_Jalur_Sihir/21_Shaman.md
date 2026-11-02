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
| **Pertumbuhan Stat Alami** | `+2 INT, +2 VIT, +1 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **18** | **65** | **22** | **26** | **18** | **42** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +2 VIT, +1 LUK`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `770` | `Base 50 + (VIT 42 * 15) + (STR 18 * 5)` |
| **Max MP** | `540` | `Base 20 + (INT 65 * 8)` |
| **Max SP** | `266` | `Base 20 + (VIT 42 * 5) + (STR 18 * 2)` *(Preserved antar battle)* |
| **ATK** | `29` | `(STR 18 * 2) + (DEX 22 * 0.5)` |
| **DEF** | `77` | `Base 5 + (VIT 42 * 1.5) + (STR 18 * 0.5)` |
| **MAT** | `132` | `Base 2 + (INT 65 * 2)` |
| **MDF** | `116` | `Base 5 + (INT 65 * 1.2) + (VIT 42 * 0.8)` |
| **Action Speed** | `32` | `Base 5 + (AGI 18 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.4%` | `85% + (DEX 22 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `6.9%` | `2% + (AGI 18 * 0.2%) + (LUK 26 * 0.05%)` |
| **Critical Rate (CRI)** | `10.0%` | `3% + (DEX 22 * 0.2%) + (LUK 26 * 0.1%)` |
| **Critical Evasion (CEV)** | `8.1%` | `(LUK 26 * 0.15%) + (VIT 42 * 0.1%)` |
| **Critical Damage (CDMG)** | `159.8%` | `150% + (STR 18 * 0.3%) + (DEX 22 * 0.2%)` |
| **Guard Efficiency (GRD)** | `121.0%` | `100% + (VIT 42 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.26%` | `VIT 42 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.95%` | `INT 65 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.56%` | `3% + (AGI 18 * 0.04%) + (VIT 42 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Rune`, `Staff`
* **Zirah & Pelindung:** `Heavy Armor`, `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Totem of Healing** | `P1: Single Target Finisher` | `White Magic` / `Earth` | `45 MP` | Semua Kawan | `a.mat * 2.5 + 150` | - | 📜 `Scroll: Totem of Healing` (`#526`) | Menancapkan totem pemulihan alam untuk party. |
| **Lv 52** | **Ancestral Spirit Ward** | `P2: Utility / Buff / Stance` | `White Magic` / `Earth` | `40 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Ancestral Spirit Ward` (`#527`) | Perlindungan arwah leluhur: Menolak 1 serangan fatal. |
| **Lv 55** | **Nature's Wrath Shock** | `P3: Multi-Target AoE` | `Black Magic` / `Electric` | `50 MP` | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Paralyze (100%) | 📜 `Scroll: Nature's Wrath Shock` (`#528`) | Kemarahan alam menyengat musuh -> Paralyze. |
| **Lv 58** | **Blood Transfusion** | `P4: Breaker / Status Infliction` | `White Magic` / `None` | `35 MP` | 1 Kawan | `a.mat * 3.5 + 200` | - | 📜 `Scroll: Blood Transfusion` (`#529`) | Mentransfer daya hidup menyembuhkan luka berat kawan. |
| **Lv 60** | **Totemic Communion of Ancestors** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Holy` | `85 MP` | Semua Kawan | `a.mat * 4.5 + 400` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Komuni arwah suci memberkati seisi party. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Cleric ["Cleric"] --> Current ["Shaman (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
