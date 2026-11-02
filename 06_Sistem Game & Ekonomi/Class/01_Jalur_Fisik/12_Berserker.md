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
| **Pertumbuhan Stat Alami** | `+3 STR, +2 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **55** | **8** | **25** | **15** | **28** | **45** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+3 STR, +2 VIT`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `1000` | `Base 50 + (VIT 45 * 15) + (STR 55 * 5)` |
| **Max MP** | `84` | `Base 20 + (INT 8 * 8)` |
| **Max SP** | `355` | `Base 20 + (VIT 45 * 5) + (STR 55 * 2)` *(Preserved antar battle)* |
| **ATK** | `122` | `(STR 55 * 2) + (DEX 25 * 0.5)` |
| **DEF** | `99` | `Base 5 + (VIT 45 * 1.5) + (STR 55 * 0.5)` |
| **MAT** | `18` | `Base 2 + (INT 8 * 2)` |
| **MDF** | `50` | `Base 5 + (INT 8 * 1.2) + (VIT 45 * 0.8)` |
| **Action Speed** | `47` | `Base 5 + (AGI 28 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `90.0%` | `85% + (DEX 25 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `8.4%` | `2% + (AGI 28 * 0.2%) + (LUK 15 * 0.05%)` |
| **Critical Rate (CRI)** | `9.5%` | `3% + (DEX 25 * 0.2%) + (LUK 15 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.8%` | `(LUK 15 * 0.15%) + (VIT 45 * 0.1%)` |
| **Critical Damage (CDMG)** | `171.5%` | `150% + (STR 55 * 0.3%) + (DEX 25 * 0.2%)` |
| **Guard Efficiency (GRD)** | `122.5%` | `100% + (VIT 45 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.35%` | `VIT 45 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.24%` | `INT 8 * 0.03%` |
| **SP Regen / Turn (TRG)** | `5.02%` | `3% + (AGI 28 * 0.04%) + (VIT 45 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Axe`, `Long Sword`
* **Zirah & Pelindung:** `Light Armor`, `Heavy Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Oblivion Guillotine** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `48 SP` | 1 Musuh | `a.atk * 4.2 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan pemenggal maut mengabaikan 30% DEF lawan. |
| **Lv 50** | **Berserker Frenzy** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `25 SP, 20% HP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Berserker Frenzy` (`#416`) | Pengorbanan darah: Korbankan 20% HP -> ATK +50% selama 3 turn. |
| **Lv 52** | **Armor Sundering** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `45 SP` | 1 Musuh | `a.atk * 3.2 - b.def * 0.05` | Vulnerable (100%) | 📜 `Scroll: Armor Sundering` (`#417`) | Meremukkan total zirah musuh -> Mengakibatkan Vulnerable. |
| **Lv 55** | **Cataclysm Tempest** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `52 SP` | Semua Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Cataclysm Tempest` (`#418`) | Badai kapak kehancuran menyapu seluruh medan laga. |
| **Lv 60** | **Ragnarok World-Breaker** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `60 SP` | Semua Musuh | `a.atk * 5.5 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hantaman akhir dunia pembelah cakrawala. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Champion ["Champion"] --> Current ["Berserker (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
