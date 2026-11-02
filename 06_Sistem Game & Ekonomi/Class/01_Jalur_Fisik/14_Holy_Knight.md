---
title: Holy Knight
class_id: 14
tier: 5
branch: Jalur Fisik (Melee / Tank)
level_cap: 60
primary_role: Sanctuary Avatar & Immortal Holy Vanguard
tags:
  - Class_Database
  - Tier_5
  - Fisik
---

# 🛡️ Database Kelas: Holy Knight
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Kesatria agung yang mengabdikan hidupnya pada kekuatan suci dan bertarung sebagai perisai bagi cahaya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Holy Knight** |
| **Class ID Database** | `CID: 14` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Paladin` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Sanctuary Avatar & Immortal Holy Vanguard` |
| **Pertumbuhan Stat Alami** | `+2.0 VIT, +1.6 INT, +1.4 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **7** | **8** | **4** | **4** | **3** | **10** |
| **Grade Evaluasi** | **Grade B** | **Grade A** | **Grade C** | **Grade C** | **Grade D** | **Grade S** |
| **Growth Rate Alami** | `+1.4/Lv` | `+1.6/Lv` | `+0.8/Lv` | `+0.8/Lv` | `+0.6/Lv` | `+2.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 VIT, +1.6 INT, +1.4 STR`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `235` | `Base 50 + (VIT 10 * 15) + (STR 7 * 5)` |
| **Max MP** | `84` | `Base 20 + (INT 8 * 8)` |
| **Max SP** | `84` | `Base 20 + (VIT 10 * 5) + (STR 7 * 2)` *(Preserved antar battle)* |
| **ATK** | `16` | `(STR 7 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `23` | `Base 5 + (VIT 10 * 1.5) + (STR 7 * 0.5)` |
| **MAT** | `18` | `Base 2 + (INT 8 * 2)` |
| **MDF** | `22` | `Base 5 + (INT 8 * 1.2) + (VIT 10 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.8%` | `2% + (AGI 3 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.2%` | `3% + (DEX 4 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.6%` | `(LUK 4 * 0.15%) + (VIT 10 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.9%` | `150% + (STR 7 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `105.0%` | `100% + (VIT 10 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.30%` | `VIT 10 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.24%` | `INT 8 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.32%` | `3% + (AGI 3 * 0.04%) + (VIT 10 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`
* **Zirah & Pelindung:** `Heavy Armor`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Divine Judgement Strike** | `P1: Single Target Finisher` | `Skill` / `Holy` | `20 MP, 35 SP` | 1 Musuh | `(a.atk * 1.5 + a.def * 2.0) - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan cahaya penghakiman suci mutlak. |
| **Lv 8** | **Holy Citadel Challenge** | `P2: Utility / Buff / Stance` | `Skill` / `Holy` | `25 MP, 25 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Holy Citadel Challenge` (`#431`) | Benteng suci abadi: Mengunci seluruh agro musuh + Regen HP party. |
| **Lv 20** | **Avatar of Light Fortress** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Holy` | `40 MP, 55 SP` | Semua Kawan | `(a.def + a.mdf) * 4.5` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Menjelma menjadi benteng cahaya absolut tak tertembus. |
| **Lv 32** | **Divine Sanctuary** | `P3: Multi-Target AoE` | `Skill` / `Holy` | `35 MP, 20 SP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Divine Sanctuary` (`#432`) | Kuil perlindungan ilahi: Party menerima damage -50% (2 turn). |
| **Lv 45** | **Guardian Vow of Light** | `P4: Breaker / Status Infliction` | `Skill` / `Holy` | `20 MP, 30 SP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Guardian Vow of Light` (`#433`) | Sumpah penjaga: Menyelamatkan kawan sekarat dari kematian. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Paladin ["Paladin"] --> Current ["Holy Knight (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
