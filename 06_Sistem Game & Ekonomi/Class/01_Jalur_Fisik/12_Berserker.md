---
title: Berserker
class_id: 12
tier: 5
branch: Jalur Fisik (Melee / Tank)
level_cap: 60
primary_role: Rage Berserker & World-Breaker Bruiser
tags:
  - Class_Database
  - Tier_5
  - Fisik
---

# 🛡️ Database Kelas: Berserker
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Pejuang ganas yang membiarkan amarah dan insting perang mendorong tubuhnya melewati rasa sakit dan rasa takut.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Berserker** |
| **Class ID Database** | `CID: 12` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Champion` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Rage Berserker & World-Breaker Bruiser` |
| **Pertumbuhan Stat Alami** | `+2.0 STR, +1.6 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **10** | **2** | **5** | **3** | **5** | **8** |
| **Grade Evaluasi** | **Grade S** | **Grade D** | **Grade C** | **Grade D** | **Grade C** | **Grade A** |
| **Growth Rate Alami** | `+2.0/Lv` | `+0.4/Lv` | `+1.0/Lv` | `+0.6/Lv` | `+1.0/Lv` | `+1.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 STR, +1.6 VIT`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `220` | `Base 50 + (VIT 8 * 15) + (STR 10 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `80` | `Base 20 + (VIT 8 * 5) + (STR 10 * 2)` *(Preserved antar battle)* |
| **ATK** | `22` | `(STR 10 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `22` | `Base 5 + (VIT 8 * 1.5) + (STR 10 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `13` | `Base 5 + (INT 2 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `12` | `Base 5 + (AGI 5 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.1%` | `2% + (AGI 5 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.3%` | `3% + (DEX 5 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.2%` | `(LUK 3 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `154.0%` | `150% + (STR 10 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.36%` | `3% + (AGI 5 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Axe`, `Long Sword`
* **Zirah & Pelindung:** `Light Armor`, `Heavy Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Oblivion Guillotine** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `48 SP` | 1 Musuh | `a.atk * 4.2 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan pemenggal maut mengabaikan 30% DEF lawan. |
| **Lv 8** | **Berserker Frenzy** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `25 SP, 20% HP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Berserker Frenzy` (`#416`) | Pengorbanan darah: Korbankan 20% HP -> ATK +50% selama 3 turn. |
| **Lv 20** | **Ragnarok World-Breaker** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `60 SP` | Semua Musuh | `a.atk * 5.5 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hantaman akhir dunia pembelah cakrawala. |
| **Lv 32** | **Armor Sundering** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `45 SP` | 1 Musuh | `a.atk * 3.2 - b.def * 0.05` | Vulnerable (100%) | 📜 `Scroll: Armor Sundering` (`#417`) | Meremukkan total zirah musuh -> Mengakibatkan Vulnerable. |
| **Lv 45** | **Cataclysm Tempest** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `52 SP` | Semua Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Cataclysm Tempest` (`#418`) | Badai kapak kehancuran menyapu seluruh medan laga. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Champion ["Champion"] --> Current ["Berserker (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
