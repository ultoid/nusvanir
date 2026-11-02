---
title: Sniper
class_id: 44
tier: 4
branch: Jalur Lincah (Ranged / Speed)
level_cap: 50
primary_role: Ballista Sniper & Critical Executioner
tags:
  - Class_Database
  - Tier_4
  - Lincah
---

# 🛡️ Database Kelas: Sniper
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penembak ahli yang sabar menunggu satu kesempatan sempurna sebelum melepaskan tembakan yang menentukan.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Sniper** |
| **Class ID Database** | `CID: 44` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Ranger` |
| **Promosi Lanjutan** | `Windrunner` |
| **Peran Utama** | `Ballista Sniper & Critical Executioner` |
| **Pertumbuhan Stat Alami** | `+3 DEX, +1 AGI, +1 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **18** | **6** | **64** | **20** | **35** | **20** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 DEX, +1 AGI, +1 LUK`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `440` | `Base 50 + (VIT 20 * 15) + (STR 18 * 5)` |
| **Max MP** | `68` | `Base 20 + (INT 6 * 8)` |
| **Max SP** | `156` | `Base 20 + (VIT 20 * 5) + (STR 18 * 2)` *(Preserved antar battle)* |
| **ATK** | `137` | `(STR 18 * 2) + (DEX 64 * 0.5)` |
| **DEF** | `44` | `Base 5 + (VIT 20 * 1.5) + (STR 18 * 0.5)` |
| **MAT** | `14` | `Base 2 + (INT 6 * 2)` |
| **MDF** | `28` | `Base 5 + (INT 6 * 1.2) + (VIT 20 * 0.8)` |
| **Action Speed** | `57` | `Base 5 + (AGI 35 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `97.8%` | `85% + (DEX 64 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `10.0%` | `2% + (AGI 35 * 0.2%) + (LUK 20 * 0.05%)` |
| **Critical Rate (CRI)** | `17.8%` | `3% + (DEX 64 * 0.2%) + (LUK 20 * 0.1%)` |
| **Critical Evasion (CEV)** | `5.0%` | `(LUK 20 * 0.15%) + (VIT 20 * 0.1%)` |
| **Critical Damage (CDMG)** | `168.2%` | `150% + (STR 18 * 0.3%) + (DEX 64 * 0.2%)` |
| **Guard Efficiency (GRD)** | `110.0%` | `100% + (VIT 20 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.60%` | `VIT 20 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.18%` | `INT 6 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.80%` | `3% + (AGI 35 * 0.04%) + (VIT 20 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Bow`, `Crossbow`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 32** | **Focus Energy** | `P1: Single Target Finisher` | `Skill` / `None` | `24 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Focus Energy` (`#556`) | Konsentrasi penuh: Serangan berikutnya dijamin Critical. |
| **Lv 35** | **Dead Eye Shot** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `36 SP` | 1 Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Dead Eye Shot` (`#557`) | Tembakan sniper mematikan ke titik vital, +40% Critical Rate. |
| **Lv 38** | **Tendon Sever** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `32 SP` | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Slow (100%) | 📜 `Scroll: Tendon Sever` (`#558`) | Memutus urat kaki musuh -> Mengakibatkan Slow berat. |
| **Lv 40** | **Storm of Arrows** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `42 SP` | Semua Musuh | `a.atk * 2.6 - b.def * 0.2` | - | 📜 `Scroll: Storm of Arrows` (`#559`) | Hujan panah beruntun mematikan ke seisi ruangan. |
| **Lv 45** | **Ballista Impact** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `50 SP` | 1 Musuh | `a.atk * 5.2 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tembakan panah balista raksasa menghujam musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Ranger ["Ranger"] --> Current ["Sniper (T4)"]
    Current --> Next_Windrunner ["Windrunner"]
```
