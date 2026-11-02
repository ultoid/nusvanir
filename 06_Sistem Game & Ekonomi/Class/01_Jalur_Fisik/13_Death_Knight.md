---
title: Death Knight
class_id: 13
tier: 5
branch: Jalur Fisik (Melee / Tank)
level_cap: 60
primary_role: Dark Bastion & Soul Siphon Dread Knight
tags:
  - Class_Database
  - Tier_5
  - Fisik
---

# 🛡️ Database Kelas: Death Knight
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Kesatria kelam yang membawa jejak kematian dalam zirah dan senjatanya, ditakuti bahkan oleh sesama prajurit.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Death Knight** |
| **Class ID Database** | `CID: 13` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Paladin` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Dark Bastion & Soul Siphon Dread Knight` |
| **Pertumbuhan Stat Alami** | `+2 VIT, +2 STR, +1 INT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **45** | **25** | **22** | **18** | **18** | **58** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 VIT, +2 STR, +1 INT`
* **Kurva EXP Kelas:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `1145` | `Base 50 + (VIT 58 * 15) + (STR 45 * 5)` |
| **Max MP** | `220` | `Base 20 + (INT 25 * 8)` |
| **Max SP** | `400` | `Base 20 + (VIT 58 * 5) + (STR 45 * 2)` *(Preserved antar battle)* |
| **ATK** | `101` | `(STR 45 * 2) + (DEX 22 * 0.5)` |
| **DEF** | `114` | `Base 5 + (VIT 58 * 1.5) + (STR 45 * 0.5)` |
| **MAT** | `52` | `Base 2 + (INT 25 * 2)` |
| **MDF** | `81` | `Base 5 + (INT 25 * 1.2) + (VIT 58 * 0.8)` |
| **Action Speed** | `32` | `Base 5 + (AGI 18 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.4%` | `85% + (DEX 22 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `6.5%` | `2% + (AGI 18 * 0.2%) + (LUK 18 * 0.05%)` |
| **Critical Rate (CRI)** | `9.2%` | `3% + (DEX 22 * 0.2%) + (LUK 18 * 0.1%)` |
| **Critical Evasion (CEV)** | `8.5%` | `(LUK 18 * 0.15%) + (VIT 58 * 0.1%)` |
| **Critical Damage (CDMG)** | `167.9%` | `150% + (STR 45 * 0.3%) + (DEX 22 * 0.2%)` |
| **Guard Efficiency (GRD)** | `129.0%` | `100% + (VIT 58 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.74%` | `VIT 58 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.75%` | `INT 25 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.88%` | `3% + (AGI 18 * 0.04%) + (VIT 58 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`, `Long Sword`
* **Zirah & Pelindung:** `Heavy Armor`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 50** | **Abyssal Smite** | `P1: Single Target Finisher` | `Skill` / `Dark` | `20 MP, 35 SP` | 1 Musuh | `a.atk * 3.5 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan kegelapan abadi menguras darah lawan. |
| **Lv 52** | **Dread Provocation** | `P2: Utility / Buff / Stance` | `Skill` / `Dark` | `20 MP, 25 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Dread Provocation` (`#434`) | Aura teror jurang: Taunt seluruh musuh + Kurangi ATK musuh -20%. |
| **Lv 55** | **Dark Bastion** | `P3: Multi-Target AoE` | `Skill` / `Dark` | `30 MP, 20 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dark Bastion` (`#435`) | Benteng kegelapan: Menyerap 40% incoming damage menjadi HP. |
| **Lv 58** | **Soul Harvest Strike** | `P4: Breaker / Status Infliction` | `Skill` / `Dark` | `25 MP, 30 SP` | 1 Musuh | `a.atk * 3.0 - b.def * 0.2` | - | 📜 `Scroll: Soul Harvest Strike` (`#436`) | Memanen jiwa musuh: Memulihkan 50% damage dealt menjadi HP. |
| **Lv 60** | **Apocalypse Unholy Wall** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Dark` | `45 MP, 55 SP` | Semua Musuh | `a.atk * 4.8 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tembok keputusasaan menelan seisi medan pertempuran. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Paladin ["Paladin"] --> Current ["Death Knight (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
