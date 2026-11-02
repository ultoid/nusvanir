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
| **Pertumbuhan Stat Alami** | `+2.0 DEX, +1.8 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **5** | **2** | **10** | **6** | **9** | **4** |
| **Grade Evaluasi** | **Grade C** | **Grade D** | **Grade S** | **Grade B** | **Grade A** | **Grade C** |
| **Growth Rate Alami** | `+1.0/Lv` | `+0.4/Lv` | `+2.0/Lv` | `+1.2/Lv` | `+1.8/Lv` | `+0.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 DEX, +1.8 AGI`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `135` | `Base 50 + (VIT 4 * 15) + (STR 5 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `50` | `Base 20 + (VIT 4 * 5) + (STR 5 * 2)` *(Preserved antar battle)* |
| **ATK** | `22` | `(STR 5 * 2) + (DEX 10 * 0.5)` |
| **DEF** | `13` | `Base 5 + (VIT 4 * 1.5) + (STR 5 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `10` | `Base 5 + (INT 2 * 1.2) + (VIT 4 * 0.8)` |
| **Action Speed** | `18` | `Base 5 + (AGI 9 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `87.0%` | `85% + (DEX 10 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.1%` | `2% + (AGI 9 * 0.2%) + (LUK 6 * 0.05%)` |
| **Critical Rate (CRI)** | `5.6%` | `3% + (DEX 10 * 0.2%) + (LUK 6 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.3%` | `(LUK 6 * 0.15%) + (VIT 4 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.5%` | `150% + (STR 5 * 0.3%) + (DEX 10 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.0%` | `100% + (VIT 4 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.12%` | `VIT 4 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.44%` | `3% + (AGI 9 * 0.04%) + (VIT 4 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Crossbow`, `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Stormbreaker Snipe** | `P1: Single Target Finisher` | `Skill` / `Air` | `48 SP` | 1 Musuh | `a.atk * 4.5 - b.def * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Tembakan panah badai mengabaikan 100% DEF lawan. |
| **Lv 8** | **Tempest Volley** | `P2: Utility / Buff / Stance` | `Skill` / `Air` | `45 SP` | Semua Musuh | `a.atk * 3.4 - b.def * 0.1` | - | 📜 `Scroll: Tempest Volley` (`#564`) | Hujan anak panah berkecepatan angin topan. |
| **Lv 20** | **Celestial Ballista Impact** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Air` | `60 SP` | 1 Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hantaman panah langit membelah ruang dan waktu. |
| **Lv 32** | **Gale Step** | `P3: Multi-Target AoE` | `Skill` / `Air` | `28 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Gale Step` (`#565`) | Langkah topan: Evasion +50% dan Kecepatan AGI +40%. |
| **Lv 45** | **Sonic Gale Destruction** | `P4: Breaker / Status Infliction` | `Skill` / `Air` | `52 SP` | 1 Musuh | `a.atk * 4.2 - b.def * 0.05` | - | 📜 `Scroll: Sonic Gale Destruction` (`#566`) | Tembakan supersonik berdaya ledak angin raksasa. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Sniper ["Sniper"] --> Current ["Windrunner (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
