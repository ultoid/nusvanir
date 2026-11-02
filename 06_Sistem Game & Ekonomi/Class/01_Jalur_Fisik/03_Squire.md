---
title: Squire
class_id: 3
tier: 2
branch: Jalur Fisik (Melee / Tank)
level_cap: 30
primary_role: Shield Tank & Protector
tags:
  - Class_Database
  - Tier_2
  - Fisik
---

# 🛡️ Database Kelas: Squire
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Calon kesatria yang belajar disiplin, tata tempur, dan nilai kehormatan sebelum layak mengangkat sumpahnya sendiri.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Squire** |
| **Class ID Database** | `CID: 3` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Fighter` |
| **Promosi Lanjutan** | `Knight` |
| **Peran Utama** | `Shield Tank & Protector` |
| **Pertumbuhan Stat Alami** | `+2 VIT, +1 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **10** | **2** | **5** | **5** | **5** | **20** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 VIT, +1 STR`
* **Kurva EXP Kelas:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `400` | `Base 50 + (VIT 20 * 15) + (STR 10 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `140` | `Base 20 + (VIT 20 * 5) + (STR 10 * 2)` *(Preserved antar battle)* |
| **ATK** | `22` | `(STR 10 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `40` | `Base 5 + (VIT 20 * 1.5) + (STR 10 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `23` | `Base 5 + (INT 2 * 1.2) + (VIT 20 * 0.8)` |
| **Action Speed** | `12` | `Base 5 + (AGI 5 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.2%` | `2% + (AGI 5 * 0.2%) + (LUK 5 * 0.05%)` |
| **Critical Rate (CRI)** | `4.5%` | `3% + (DEX 5 * 0.2%) + (LUK 5 * 0.1%)` |
| **Critical Evasion (CEV)** | `2.8%` | `(LUK 5 * 0.15%) + (VIT 20 * 0.1%)` |
| **Critical Damage (CDMG)** | `154.0%` | `150% + (STR 10 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `110.0%` | `100% + (VIT 20 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.60%` | `VIT 20 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.60%` | `3% + (AGI 5 * 0.04%) + (VIT 20 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`, `Spear`
* **Zirah & Pelindung:** `Heavy Armor`, `Light Shield`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 10** | **Heavy Shield Slam** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `(a.atk * 0.7 + a.def * 1.0) - b.def * 0.4` | Stun (100%) | 📜 `Scroll: Heavy Shield Slam` (`#419`) | Hantaman perisai berat skala DEF -> Mengakibatkan Stun. |
| **Lv 12** | **Challenging Roar** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `15 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Challenging Roar` (`#420`) | Tantangan perang -> Mengakibatkan Taunt (Agro) ke seluruh musuh. |
| **Lv 15** | **Shield Wall** | `P3: Multi-Target AoE` | `Skill` / `None` | `20 SP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Shield Wall` (`#421`) | Dinding tameng: Mengurangi damage fisik yang diterima party -30%. |
| **Lv 18** | **Intercept** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `16 SP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Intercept` (`#422`) | Pasang badan: Melindungi kawan sekarat dan menerima 50% damage-nya. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Fighter ["Fighter"] --> Current ["Squire (T2)"]
    Current --> Next_Knight ["Knight"]
```
