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
| **Pertumbuhan Stat Alami** | `+1.2 VIT, +0.8 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **4** | **1** | **3** | **2** | **2** | **6** |
| **Grade Evaluasi** | **Grade C** | **Grade E** | **Grade D** | **Grade D** | **Grade D** | **Grade B** |
| **Growth Rate Alami** | `+0.8/Lv` | `+0.2/Lv` | `+0.6/Lv` | `+0.4/Lv` | `+0.4/Lv` | `+1.2/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.2 VIT, +0.8 STR`
* **Kurva EXP & Batas Level:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `160` | `Base 50 + (VIT 6 * 15) + (STR 4 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `58` | `Base 20 + (VIT 6 * 5) + (STR 4 * 2)` *(Preserved antar battle)* |
| **ATK** | `9` | `(STR 4 * 2) + (DEX 3 * 0.5)` |
| **DEF** | `16` | `Base 5 + (VIT 6 * 1.5) + (STR 4 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `10` | `Base 5 + (INT 1 * 1.2) + (VIT 6 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.6%` | `85% + (DEX 3 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.5%` | `2% + (AGI 2 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `3.8%` | `3% + (DEX 3 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 2 * 0.15%) + (VIT 6 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.8%` | `150% + (STR 4 * 0.3%) + (DEX 3 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.0%` | `100% + (VIT 6 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.18%` | `VIT 6 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.20%` | `3% + (AGI 2 * 0.04%) + (VIT 6 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`, `Spear`
* **Zirah & Pelindung:** `Heavy Armor`, `Light Shield`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Heavy Shield Slam** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `(a.atk * 0.7 + a.def * 1.0) - b.def * 0.4` | Stun (100%) | 📜 `Scroll: Heavy Shield Slam` (`#419`) | Hantaman perisai berat skala DEF -> Mengakibatkan Stun. |
| **Lv 5** | **Challenging Roar** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `15 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Challenging Roar` (`#420`) | Tantangan perang -> Mengakibatkan Taunt (Agro) ke seluruh musuh. |
| **Lv 10** | **Shield Wall** | `P3: Multi-Target AoE` | `Skill` / `None` | `20 SP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Shield Wall` (`#421`) | Dinding tameng: Mengurangi damage fisik yang diterima party -30%. |
| **Lv 18** | **Intercept** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `16 SP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Intercept` (`#422`) | Pasang badan: Melindungi kawan sekarat dan menerima 50% damage-nya. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Fighter ["Fighter"] --> Current ["Squire (T2)"]
    Current --> Next_Knight ["Knight"]
```
