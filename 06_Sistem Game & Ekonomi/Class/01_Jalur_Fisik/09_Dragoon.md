---
title: Dragoon
class_id: 9
tier: 4
branch: Jalur Fisik (Melee / Tank)
level_cap: 50
primary_role: Aerial Dragoon & High-Mobility Boss Killer
tags:
  - Class_Database
  - Tier_4
  - Fisik
---

# 🛡️ Database Kelas: Dragoon
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Prajurit tombak yang menguasai lompatan dan serangan dari atas, meniru keganasan makhluk bersayap dan naga.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Dragoon** |
| **Class ID Database** | `CID: 9` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Knight` |
| **Promosi Lanjutan** | `Sky Sovereign` |
| **Peran Utama** | `Aerial Dragoon & High-Mobility Boss Killer` |
| **Pertumbuhan Stat Alami** | `+2 STR, +2 AGI, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **56** | **6** | **22** | **12** | **36** | **30** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 STR, +2 AGI, +1 DEX`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `780` | `Base 50 + (VIT 30 * 15) + (STR 56 * 5)` |
| **Max MP** | `68` | `Base 20 + (INT 6 * 8)` |
| **Max SP** | `282` | `Base 20 + (VIT 30 * 5) + (STR 56 * 2)` *(Preserved antar battle)* |
| **ATK** | `123` | `(STR 56 * 2) + (DEX 22 * 0.5)` |
| **DEF** | `78` | `Base 5 + (VIT 30 * 1.5) + (STR 56 * 0.5)` |
| **MAT** | `14` | `Base 2 + (INT 6 * 2)` |
| **MDF** | `36` | `Base 5 + (INT 6 * 1.2) + (VIT 30 * 0.8)` |
| **Action Speed** | `59` | `Base 5 + (AGI 36 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.4%` | `85% + (DEX 22 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `9.8%` | `2% + (AGI 36 * 0.2%) + (LUK 12 * 0.05%)` |
| **Critical Rate (CRI)** | `8.6%` | `3% + (DEX 22 * 0.2%) + (LUK 12 * 0.1%)` |
| **Critical Evasion (CEV)** | `4.8%` | `(LUK 12 * 0.15%) + (VIT 30 * 0.1%)` |
| **Critical Damage (CDMG)** | `171.2%` | `150% + (STR 56 * 0.3%) + (DEX 22 * 0.2%)` |
| **Guard Efficiency (GRD)** | `115.0%` | `100% + (VIT 30 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.90%` | `VIT 30 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.18%` | `INT 6 * 0.03%` |
| **SP Regen / Turn (TRG)** | `5.04%` | `3% + (AGI 36 * 0.04%) + (VIT 30 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Spear`
* **Zirah & Pelindung:** `Heavy Armor`, `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 35** | **Dragon Leap** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `30 SP` | 1 Musuh | `a.atk * 3.0 - b.def * 0.2` | - | 📜 `Scroll: Dragon Leap` (`#437`) | Melompat tinggi ke angkasa lalu menghujam dengan tombak naga. |
| **Lv 38** | **Draconic Thrust** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `24 SP` | 1 Musuh | `a.atk * 2.4 - b.def * 0.1` | - | 📜 `Scroll: Draconic Thrust` (`#438`) | Tikaman tombak naga menembus 35% DEF target. |
| **Lv 40** | **Dragon Scale Guard** | `P3: Multi-Target AoE` | `Skill` / `None` | `20 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Scale Guard` (`#439`) | Sisik pelindung naga: Kebal efek status buruk + DEF +30%. |
| **Lv 42** | **Wyvern Dive** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `38 SP` | Semua Musuh | `a.atk * 2.5 - b.def * 0.2` | - | 📜 `Scroll: Wyvern Dive` (`#440`) | Hantaman menyelam dari langit menyapu seluruh musuh. |
| **Lv 45** | **Dragon King Roar** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Fire` | `50 SP` | Semua Musuh | `a.atk * 4.5 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Raungan naga purba membakar seisi ruangan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Knight ["Knight"] --> Current ["Dragoon (T4)"]
    Current --> Next_Sky_Sovereign ["Sky Sovereign"]
```
