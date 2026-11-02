---
title: Sky Sovereign
class_id: 16
tier: 5
branch: Jalur Fisik (Melee / Tank)
level_cap: 60
primary_role: Sky Conqueror & Celestial Skystrike Sovereign
tags:
  - Class_Database
  - Tier_5
  - Fisik
---

# 🛡️ Database Kelas: Sky Sovereign
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Ahli tombak legendaris yang menguasai langit dan medan tinggi seolah keduanya merupakan bagian dari tubuhnya sendiri.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Sky Sovereign** |
| **Class ID Database** | `CID: 16` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Dragoon` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Sky Conqueror & Celestial Skystrike Sovereign` |
| **Pertumbuhan Stat Alami** | `+3 STR, +2 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **62** | **10** | **28** | **15** | **48** | **38** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 STR, +2 AGI`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `930` | `Base 50 + (VIT 38 * 15) + (STR 62 * 5)` |
| **Max MP** | `100` | `Base 20 + (INT 10 * 8)` |
| **Max SP** | `334` | `Base 20 + (VIT 38 * 5) + (STR 62 * 2)` *(Preserved antar battle)* |
| **ATK** | `138` | `(STR 62 * 2) + (DEX 28 * 0.5)` |
| **DEF** | `93` | `Base 5 + (VIT 38 * 1.5) + (STR 62 * 0.5)` |
| **MAT** | `22` | `Base 2 + (INT 10 * 2)` |
| **MDF** | `47` | `Base 5 + (INT 10 * 1.2) + (VIT 38 * 0.8)` |
| **Action Speed** | `77` | `Base 5 + (AGI 48 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `90.6%` | `85% + (DEX 28 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `12.4%` | `2% + (AGI 48 * 0.2%) + (LUK 15 * 0.05%)` |
| **Critical Rate (CRI)** | `10.1%` | `3% + (DEX 28 * 0.2%) + (LUK 15 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.1%` | `(LUK 15 * 0.15%) + (VIT 38 * 0.1%)` |
| **Critical Damage (CDMG)** | `174.2%` | `150% + (STR 62 * 0.3%) + (DEX 28 * 0.2%)` |
| **Guard Efficiency (GRD)** | `119.0%` | `100% + (VIT 38 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.14%` | `VIT 38 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.30%` | `INT 10 * 0.03%` |
| **SP Regen / Turn (TRG)** | `5.68%` | `3% + (AGI 48 * 0.04%) + (VIT 38 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Spear`
* **Zirah & Pelindung:** `Heavy Armor`, `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Celestial Skystrike** | `P1: Single Target Finisher` | `Skill` / `Air` | `45 SP` | 1 Musuh | `a.atk * 4.2 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tikaman tombak cakrawala dari atas awan. |
| **Lv 52** | **Gale Impalement** | `P2: Utility / Buff / Stance` | `Skill` / `Air` | `38 SP` | 1 Musuh | `a.atk * 3.4 - b.def * 0.05` | - | 📜 `Scroll: Gale Impalement` (`#441`) | Hembusan badai menusuk menembus 50% DEF lawan. |
| **Lv 55** | **Sovereign Dive** | `P3: Multi-Target AoE` | `Skill` / `Air` | `50 SP` | Semua Musuh | `a.atk * 3.5 - b.def * 0.15` | - | 📜 `Scroll: Sovereign Dive` (`#442`) | Menukik dari langit laksana petir menyapu seluruh musuh. |
| **Lv 58** | **Dragon King Awakening** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `35 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon King Awakening` (`#443`) | Kebangkitan raja langit: Kecepatan (AGI) +40% dan Critical +30%. |
| **Lv 60** | **Heavenly Dragon Descent** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Air` | `60 SP` | Semua Musuh | `a.atk * 5.8 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Turunnya naga kayangan meremukkan daratan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Dragoon ["Dragoon"] --> Current ["Sky Sovereign (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
