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
| **Pertumbuhan Stat Alami** | `+2 VIT, +2 INT, +1 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **42** | **30** | **22** | **20** | **16** | **60** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 VIT, +2 INT, +1 STR`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `1160` | `Base 50 + (VIT 60 * 15) + (STR 42 * 5)` |
| **Max MP** | `260` | `Base 20 + (INT 30 * 8)` |
| **Max SP** | `404` | `Base 20 + (VIT 60 * 5) + (STR 42 * 2)` *(Preserved antar battle)* |
| **ATK** | `95` | `(STR 42 * 2) + (DEX 22 * 0.5)` |
| **DEF** | `116` | `Base 5 + (VIT 60 * 1.5) + (STR 42 * 0.5)` |
| **MAT** | `62` | `Base 2 + (INT 30 * 2)` |
| **MDF** | `89` | `Base 5 + (INT 30 * 1.2) + (VIT 60 * 0.8)` |
| **Action Speed** | `29` | `Base 5 + (AGI 16 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.4%` | `85% + (DEX 22 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `6.2%` | `2% + (AGI 16 * 0.2%) + (LUK 20 * 0.05%)` |
| **Critical Rate (CRI)** | `9.4%` | `3% + (DEX 22 * 0.2%) + (LUK 20 * 0.1%)` |
| **Critical Evasion (CEV)** | `9.0%` | `(LUK 20 * 0.15%) + (VIT 60 * 0.1%)` |
| **Critical Damage (CDMG)** | `167.0%` | `150% + (STR 42 * 0.3%) + (DEX 22 * 0.2%)` |
| **Guard Efficiency (GRD)** | `130.0%` | `100% + (VIT 60 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.80%` | `VIT 60 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.90%` | `INT 30 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.84%` | `3% + (AGI 16 * 0.04%) + (VIT 60 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`
* **Zirah & Pelindung:** `Heavy Armor`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `White Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Divine Judgement Strike** | `P1: Single Target Finisher` | `Skill` / `Holy` | `20 MP, 35 SP` | 1 Musuh | `(a.atk * 1.5 + a.def * 2.0) - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan cahaya penghakiman suci mutlak. |
| **Lv 52** | **Holy Citadel Challenge** | `P2: Utility / Buff / Stance` | `Skill` / `Holy` | `25 MP, 25 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Holy Citadel Challenge` (`#431`) | Benteng suci abadi: Mengunci seluruh agro musuh + Regen HP party. |
| **Lv 55** | **Divine Sanctuary** | `P3: Multi-Target AoE` | `Skill` / `Holy` | `35 MP, 20 SP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Divine Sanctuary` (`#432`) | Kuil perlindungan ilahi: Party menerima damage -50% (2 turn). |
| **Lv 58** | **Guardian Vow of Light** | `P4: Breaker / Status Infliction` | `Skill` / `Holy` | `20 MP, 30 SP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Guardian Vow of Light` (`#433`) | Sumpah penjaga: Menyelamatkan kawan sekarat dari kematian. |
| **Lv 60** | **Avatar of Light Fortress** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Holy` | `40 MP, 55 SP` | Semua Kawan | `(a.def + a.mdf) * 4.5` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Menjelma menjadi benteng cahaya absolut tak tertembus. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Paladin ["Paladin"] --> Current ["Holy Knight (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
