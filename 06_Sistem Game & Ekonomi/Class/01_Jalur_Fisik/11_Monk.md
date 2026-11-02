---
title: Monk
class_id: 11
tier: 4
branch: Jalur Fisik (Melee / Tank)
level_cap: 50
primary_role: Asura Chi Burst & Evasion Master
tags:
  - Class_Database
  - Tier_4
  - Fisik
---

# 🛡️ Database Kelas: Monk
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Pertapa tempur yang menyelaraskan tubuh, pikiran, dan napas untuk melampaui batas kekuatan manusia biasa.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Monk** |
| **Class ID Database** | `CID: 11` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Martial Artist` |
| **Promosi Lanjutan** | `Brahma` |
| **Peran Utama** | `Asura Chi Burst & Evasion Master` |
| **Pertumbuhan Stat Alami** | `+1.8 AGI, +1.6 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **8** | **4** | **4** | **3** | **9** | **5** |
| **Grade Evaluasi** | **Grade A** | **Grade C** | **Grade C** | **Grade D** | **Grade A** | **Grade C** |
| **Growth Rate Alami** | `+1.6/Lv` | `+0.8/Lv` | `+0.8/Lv` | `+0.6/Lv` | `+1.8/Lv` | `+1.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 AGI, +1.6 STR`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `165` | `Base 50 + (VIT 5 * 15) + (STR 8 * 5)` |
| **Max MP** | `52` | `Base 20 + (INT 4 * 8)` |
| **Max SP** | `61` | `Base 20 + (VIT 5 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `18` | `(STR 8 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `16` | `Base 5 + (VIT 5 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `10` | `Base 2 + (INT 4 * 2)` |
| **MDF** | `13` | `Base 5 + (INT 4 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `18` | `Base 5 + (AGI 9 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.9%` | `2% + (AGI 9 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.1%` | `3% + (DEX 4 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 3 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.2%` | `150% + (STR 8 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.12%` | `INT 4 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.46%` | `3% + (AGI 9 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Gloves`, `Spear`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Meteor Barrage** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `36 SP` | 1 Musuh | `(a.atk * 0.7 - b.def * 0.08) * 5` | - | 📜 `Scroll: Meteor Barrage` (`#452`) | 5 pukulan meteor berkecepatan supranatural. |
| **Lv 6** | **Chi Hyper-Burst** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `30 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Chi Hyper-Burst` (`#453`) | Pelepasan chi batin: Memulihkan 40% SP + Imun debuff (2 turn). |
| **Lv 15** | **Asura Lotus Wrath** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `50 SP` | 1 Musuh | `a.atk * 5.2 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Amarah Asura menembus raga musuh tanpa sisa. |
| **Lv 25** | **Buddha's Palm** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `35 SP` | Semua Musuh | `a.atk * 2.4 - b.def * 0.2` | - | 📜 `Scroll: Buddha's Palm` (`#454`) | Telapak sang Buddha menghantam tanah menekan seluruh musuh. |
| **Lv 35** | **Sixty-Four Palms** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `40 SP` | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Stun (100%) | 📜 `Scroll: Sixty-Four Palms` (`#455`) | 64 totokan meridian menutup aliran hidup -> Mengakibatkan Stun. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Martial_Artist ["Martial Artist"] --> Current ["Monk (T4)"]
    Current --> Next_Brahma ["Brahma"]
```
