---
title: Cleric
class_id: 22
tier: 3
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 40
primary_role: Party Sustain & Cleanse Healer
tags:
  - Class_Database
  - Tier_3
  - Sihir
---

# 🛡️ Database Kelas: Cleric
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 3` | **Batas Level:** `Lv. 1 – 40`

Rohaniwan pengembara yang membawa penyembuhan, doa, dan perlindungan bagi mereka yang berjuang di sisinya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Cleric** |
| **Class ID Database** | `CID: 22` |
| **Tier Penguasaan** | `Tier 3` *(Level Cap: Lv. 40)* |
| **Promosi Dari** | `Acolyte` |
| **Promosi Lanjutan** | `Priest, Shaman` |
| **Peran Utama** | `Party Sustain & Cleanse Healer` |
| **Pertumbuhan Stat Alami** | `+2 INT, +1 VIT, +1 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **6** | **32** | **12** | **12** | **10** | **22** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +1 VIT, +1 LUK`
* **Kurva EXP Kelas:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `410` | `Base 50 + (VIT 22 * 15) + (STR 6 * 5)` |
| **Max MP** | `276` | `Base 20 + (INT 32 * 8)` |
| **Max SP** | `142` | `Base 20 + (VIT 22 * 5) + (STR 6 * 2)` *(Preserved antar battle)* |
| **ATK** | `12` | `(STR 6 * 2) + (DEX 12 * 0.5)` |
| **DEF** | `41` | `Base 5 + (VIT 22 * 1.5) + (STR 6 * 0.5)` |
| **MAT** | `66` | `Base 2 + (INT 32 * 2)` |
| **MDF** | `60` | `Base 5 + (INT 32 * 1.2) + (VIT 22 * 0.8)` |
| **Action Speed** | `20` | `Base 5 + (AGI 10 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `87.4%` | `85% + (DEX 12 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.6%` | `2% + (AGI 10 * 0.2%) + (LUK 12 * 0.05%)` |
| **Critical Rate (CRI)** | `6.6%` | `3% + (DEX 12 * 0.2%) + (LUK 12 * 0.1%)` |
| **Critical Evasion (CEV)** | `4.0%` | `(LUK 12 * 0.15%) + (VIT 22 * 0.1%)` |
| **Critical Damage (CDMG)** | `154.2%` | `150% + (STR 6 * 0.3%) + (DEX 12 * 0.2%)` |
| **Guard Efficiency (GRD)** | `111.0%` | `100% + (VIT 22 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.66%` | `VIT 22 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.96%` | `INT 32 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.84%` | `3% + (AGI 10 * 0.04%) + (VIT 22 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 12** | **Silence Ray** | `P1: Single Target Finisher` | `White Magic` / `Holy` | `14 MP` | 1 Musuh | `a.mat * 1.5 - b.mdf * 0.3` | Silence (100%) | 📜 `Scroll: Silence Ray` (`#513`) | Sinar suci penyegel mantra -> Mengakibatkan Silence. |
| **Lv 18** | **Medica Wave** | `P2: Utility / Buff / Stance` | `White Magic` / `Holy` | `26 MP` | Semua Kawan | `a.mat * 2.2 + 120` | - | 📜 `Scroll: Medica Wave` (`#514`) | Gelombang mukjizat menyembuhkan seluruh kawan. |
| **Lv 22** | **Sacred Restoration** | `P3: Multi-Target AoE` | `White Magic` / `Holy` | `28 MP` | 1 Kawan | `a.mat * 4.5 + 250` | - | 📜 `Scroll: Sacred Restoration` (`#515`) | Pemulihan berkah besar pada kawan sekarat. |
| **Lv 25** | **Cleanse All** | `P4: Breaker / Status Infliction` | `White Magic` / `None` | `24 MP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Cleanse All` (`#516`) | Menghapus seluruh efek status buruk pada target. |
| **Lv 30** | **Raise** | `P5: Jurus Pamungkas (Ultimate)` | `White Magic` / `None` | `45 MP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Raise` (`#517`) | Menghidupkan kawan yang gugur (Death) dengan 50% HP. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Acolyte ["Acolyte"] --> Current ["Cleric (T3)"]
    Current --> Next_Priest ["Priest"]
    Current --> Next_Shaman ["Shaman"]
```
