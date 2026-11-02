---
title: Rogue
class_id: 43
tier: 3
branch: Jalur Lincah (Ranged / Speed)
level_cap: 40
primary_role: Shadow Bleed & Evasive Dual Striker
tags:
  - Class_Database
  - Tier_3
  - Lincah
---

# 🛡️ Database Kelas: Rogue
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 3` | **Batas Level:** `Lv. 1 – 40`

Petualang oportunis yang mengandalkan kelicikan, kecepatan, dan serangan tepat untuk memenangkan pertarungan dengan caranya sendiri.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Rogue** |
| **Class ID Database** | `CID: 43` |
| **Tier Penguasaan** | `Tier 3` *(Level Cap: Lv. 40)* |
| **Promosi Dari** | `Thief` |
| **Promosi Lanjutan** | `Assassin` |
| **Peran Utama** | `Shadow Bleed & Evasive Dual Striker` |
| **Pertumbuhan Stat Alami** | `+2 AGI, +1 DEX, +1 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **12** | **4** | **24** | **18** | **32** | **10** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 AGI, +1 DEX, +1 LUK`
* **Kurva EXP Kelas:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `260` | `Base 50 + (VIT 10 * 15) + (STR 12 * 5)` |
| **Max MP** | `52` | `Base 20 + (INT 4 * 8)` |
| **Max SP** | `94` | `Base 20 + (VIT 10 * 5) + (STR 12 * 2)` *(Preserved antar battle)* |
| **ATK** | `54` | `(STR 12 * 2) + (DEX 24 * 0.5)` |
| **DEF** | `26` | `Base 5 + (VIT 10 * 1.5) + (STR 12 * 0.5)` |
| **MAT** | `10` | `Base 2 + (INT 4 * 2)` |
| **MDF** | `17` | `Base 5 + (INT 4 * 1.2) + (VIT 10 * 0.8)` |
| **Action Speed** | `53` | `Base 5 + (AGI 32 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.8%` | `85% + (DEX 24 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `9.3%` | `2% + (AGI 32 * 0.2%) + (LUK 18 * 0.05%)` |
| **Critical Rate (CRI)** | `9.6%` | `3% + (DEX 24 * 0.2%) + (LUK 18 * 0.1%)` |
| **Critical Evasion (CEV)** | `3.7%` | `(LUK 18 * 0.15%) + (VIT 10 * 0.1%)` |
| **Critical Damage (CDMG)** | `158.4%` | `150% + (STR 12 * 0.3%) + (DEX 24 * 0.2%)` |
| **Guard Efficiency (GRD)** | `105.0%` | `100% + (VIT 10 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.30%` | `VIT 10 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.12%` | `INT 4 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.48%` | `3% + (AGI 32 * 0.04%) + (VIT 10 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 15** | **Venom Strike** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `a.atk * 1.8 - b.def * 0.3` | Poison (100%) | 📜 `Scroll: Venom Strike` (`#571`) | Serangan belati beracun -> Mengakibatkan Poison pasti. |
| **Lv 22** | **Mutilate** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `24 SP` | 1 Musuh | `a.atk * 2.6 - b.def * 0.2` | Bleed (100%) | 📜 `Scroll: Mutilate` (`#572`) | Tikaman belati ganda -> Mengakibatkan Bleed. |
| **Lv 24** | **Shadow Meld** | `P3: Multi-Target AoE` | `Skill` / `None` | `20 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Shadow Meld` (`#573`) | Masuk mode Stealth: Evasion +60%, tidak dapat ditarget (1 turn). |
| **Lv 28** | **Toxic Cascade** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `26 SP` | Semua Musuh | `a.atk * 1.6 - b.def * 0.2` | Poison (100%) | 📜 `Scroll: Toxic Cascade` (`#574`) | Tebasan berputar menebar racun -> Mengakibatkan Poison ke semua. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Thief ["Thief"] --> Current ["Rogue (T3)"]
    Current --> Next_Assassin ["Assassin"]
```
