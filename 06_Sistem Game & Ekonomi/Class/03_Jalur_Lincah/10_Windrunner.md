---
title: Windrunner
class_id: 48
tier: 5
branch: Jalur Lincah (Ranged / Speed)
level_cap: 60
primary_role: Sonic Tempest & Celestial Windrunner
tags:
  - Class_Database
  - Tier_5
  - Lincah
---

# 🛡️ Database Kelas: Windrunner
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Pemanah lincah yang memanfaatkan kecepatan, medan terbuka, dan hembusan angin untuk selalu selangkah di depan lawan.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Windrunner** |
| **Class ID Database** | `CID: 48` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Sniper` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Sonic Tempest & Celestial Windrunner` |
| **Pertumbuhan Stat Alami** | `+3 DEX, +2 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **25** | **12** | **75** | **26** | **62** | **26** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 DEX, +2 AGI`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `565` | `Base 50 + (VIT 26 * 15) + (STR 25 * 5)` |
| **Max MP** | `116` | `Base 20 + (INT 12 * 8)` |
| **Max SP** | `200` | `Base 20 + (VIT 26 * 5) + (STR 25 * 2)` *(Preserved antar battle)* |
| **ATK** | `162` | `(STR 25 * 2) + (DEX 75 * 0.5)` |
| **DEF** | `56` | `Base 5 + (VIT 26 * 1.5) + (STR 25 * 0.5)` |
| **MAT** | `26` | `Base 2 + (INT 12 * 2)` |
| **MDF** | `39` | `Base 5 + (INT 12 * 1.2) + (VIT 26 * 0.8)` |
| **Action Speed** | `98` | `Base 5 + (AGI 62 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `100.0%` | `85% + (DEX 75 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `15.7%` | `2% + (AGI 62 * 0.2%) + (LUK 26 * 0.05%)` |
| **Critical Rate (CRI)** | `20.6%` | `3% + (DEX 75 * 0.2%) + (LUK 26 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.5%` | `(LUK 26 * 0.15%) + (VIT 26 * 0.1%)` |
| **Critical Damage (CDMG)** | `172.5%` | `150% + (STR 25 * 0.3%) + (DEX 75 * 0.2%)` |
| **Guard Efficiency (GRD)** | `113.0%` | `100% + (VIT 26 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.78%` | `VIT 26 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.36%` | `INT 12 * 0.03%` |
| **SP Regen / Turn (TRG)** | `6.00%` | `3% + (AGI 62 * 0.04%) + (VIT 26 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Crossbow`, `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Stormbreaker Snipe** | `P1: Single Target Finisher` | `Skill` / `Air` | `48 SP` | 1 Musuh | `a.atk * 4.5 - b.def * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Tembakan panah badai mengabaikan 100% DEF lawan. |
| **Lv 52** | **Tempest Volley** | `P2: Utility / Buff / Stance` | `Skill` / `Air` | `45 SP` | Semua Musuh | `a.atk * 3.4 - b.def * 0.1` | - | 📜 `Scroll: Tempest Volley` (`#564`) | Hujan anak panah berkecepatan angin topan. |
| **Lv 55** | **Gale Step** | `P3: Multi-Target AoE` | `Skill` / `Air` | `28 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Gale Step` (`#565`) | Langkah topan: Evasion +50% dan Kecepatan AGI +40%. |
| **Lv 58** | **Sonic Gale Destruction** | `P4: Breaker / Status Infliction` | `Skill` / `Air` | `52 SP` | 1 Musuh | `a.atk * 4.2 - b.def * 0.05` | - | 📜 `Scroll: Sonic Gale Destruction` (`#566`) | Tembakan supersonik berdaya ledak angin raksasa. |
| **Lv 60** | **Celestial Ballista Impact** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Air` | `60 SP` | 1 Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hantaman panah langit membelah ruang dan waktu. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Sniper ["Sniper"] --> Current ["Windrunner (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
