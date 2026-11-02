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
| **Pertumbuhan Stat Alami** | `+1.4 INT, +1.4 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **7** | **3** | **4** | **2** | **7** |
| **Grade Evaluasi** | **Grade D** | **Grade B** | **Grade D** | **Grade C** | **Grade D** | **Grade B** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.4/Lv` | `+0.6/Lv` | `+0.8/Lv` | `+0.4/Lv` | `+1.4/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.4 INT, +1.4 VIT`
* **Kurva EXP & Batas Level:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `165` | `Base 50 + (VIT 7 * 15) + (STR 2 * 5)` |
| **Max MP** | `76` | `Base 20 + (INT 7 * 8)` |
| **Max SP** | `59` | `Base 20 + (VIT 7 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `3` | `(STR 2 * 2) + (DEX 3 * 0.5)` |
| **DEF** | `16` | `Base 5 + (VIT 7 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `16` | `Base 2 + (INT 7 * 2)` |
| **MDF** | `18` | `Base 5 + (INT 7 * 1.2) + (VIT 7 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.6%` | `85% + (DEX 3 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.6%` | `2% + (AGI 2 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.0%` | `3% + (DEX 3 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.3%` | `(LUK 4 * 0.15%) + (VIT 7 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.2%` | `150% + (STR 2 * 0.3%) + (DEX 3 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.5%` | `100% + (VIT 7 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.21%` | `VIT 7 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.21%` | `INT 7 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.22%` | `3% + (AGI 2 * 0.04%) + (VIT 7 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Silence Ray** | `P1: Single Target Finisher` | `White Magic` / `Holy` | `14 MP` | 1 Musuh | `a.mat * 1.5 - b.mdf * 0.3` | Silence (100%) | 📜 `Scroll: Silence Ray` (`#513`) | Sinar suci penyegel mantra -> Mengakibatkan Silence. |
| **Lv 5** | **Medica Wave** | `P2: Utility / Buff / Stance` | `White Magic` / `Holy` | `26 MP` | Semua Kawan | `a.mat * 2.2 + 120` | - | 📜 `Scroll: Medica Wave` (`#514`) | Gelombang mukjizat menyembuhkan seluruh kawan. |
| **Lv 10** | **Sacred Restoration** | `P3: Multi-Target AoE` | `White Magic` / `Holy` | `28 MP` | 1 Kawan | `a.mat * 4.5 + 250` | - | 📜 `Scroll: Sacred Restoration` (`#515`) | Pemulihan berkah besar pada kawan sekarat. |
| **Lv 18** | **Cleanse All** | `P4: Breaker / Status Infliction` | `White Magic` / `None` | `24 MP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Cleanse All` (`#516`) | Menghapus seluruh efek status buruk pada target. |
| **Lv 28** | **Raise** | `P5: Jurus Pamungkas (Ultimate)` | `White Magic` / `None` | `45 MP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Raise` (`#517`) | Menghidupkan kawan yang gugur (Death) dengan 50% HP. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Acolyte ["Acolyte"] --> Current ["Cleric (T3)"]
    Current --> Next_Priest ["Priest"]
    Current --> Next_Shaman ["Shaman"]
```
