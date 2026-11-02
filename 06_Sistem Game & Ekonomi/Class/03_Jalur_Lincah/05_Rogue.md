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
| **Pertumbuhan Stat Alami** | `+1.6 AGI, +1.2 DEX, +1.0 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **3** | **1** | **6** | **5** | **8** | **2** |
| **Grade Evaluasi** | **Grade D** | **Grade E** | **Grade B** | **Grade C** | **Grade A** | **Grade D** |
| **Growth Rate Alami** | `+0.6/Lv` | `+0.2/Lv` | `+1.2/Lv` | `+1.0/Lv` | `+1.6/Lv` | `+0.4/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.6 AGI, +1.2 DEX, +1.0 LUK`
* **Kurva EXP & Batas Level:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `95` | `Base 50 + (VIT 2 * 15) + (STR 3 * 5)` |
| **Max MP** | `28` | `Base 20 + (INT 1 * 8)` |
| **Max SP** | `36` | `Base 20 + (VIT 2 * 5) + (STR 3 * 2)` *(Preserved antar battle)* |
| **ATK** | `13` | `(STR 3 * 2) + (DEX 6 * 0.5)` |
| **DEF** | `9` | `Base 5 + (VIT 2 * 1.5) + (STR 3 * 0.5)` |
| **MAT** | `4` | `Base 2 + (INT 1 * 2)` |
| **MDF** | `7` | `Base 5 + (INT 1 * 1.2) + (VIT 2 * 0.8)` |
| **Action Speed** | `17` | `Base 5 + (AGI 8 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.2%` | `85% + (DEX 6 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.9%` | `2% + (AGI 8 * 0.2%) + (LUK 5 * 0.05%)` |
| **Critical Rate (CRI)** | `4.7%` | `3% + (DEX 6 * 0.2%) + (LUK 5 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 5 * 0.15%) + (VIT 2 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.1%` | `150% + (STR 3 * 0.3%) + (DEX 6 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.0%` | `100% + (VIT 2 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.06%` | `VIT 2 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.03%` | `INT 1 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.36%` | `3% + (AGI 8 * 0.04%) + (VIT 2 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Venom Strike** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `18 SP` | 1 Musuh | `a.atk * 1.8 - b.def * 0.3` | Poison (100%) | 📜 `Scroll: Venom Strike` (`#571`) | Serangan belati beracun -> Mengakibatkan Poison pasti. |
| **Lv 6** | **Mutilate** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `24 SP` | 1 Musuh | `a.atk * 2.6 - b.def * 0.2` | Bleed (100%) | 📜 `Scroll: Mutilate` (`#572`) | Tikaman belati ganda -> Mengakibatkan Bleed. |
| **Lv 12** | **Shadow Meld** | `P3: Multi-Target AoE` | `Skill` / `None` | `20 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Shadow Meld` (`#573`) | Masuk mode Stealth: Evasion +60%, tidak dapat ditarget (1 turn). |
| **Lv 22** | **Toxic Cascade** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `26 SP` | Semua Musuh | `a.atk * 1.6 - b.def * 0.2` | Poison (100%) | 📜 `Scroll: Toxic Cascade` (`#574`) | Tebasan berputar menebar racun -> Mengakibatkan Poison ke semua. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Thief ["Thief"] --> Current ["Rogue (T3)"]
    Current --> Next_Assassin ["Assassin"]
```
