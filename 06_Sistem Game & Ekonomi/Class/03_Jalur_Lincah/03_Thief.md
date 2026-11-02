---
title: Thief
class_id: 41
tier: 2
branch: Jalur Lincah (Ranged / Speed)
level_cap: 30
primary_role: Stealth Infiltrator & Resource Stealer
tags:
  - Class_Database
  - Tier_2
  - Lincah
---

# 🛡️ Database Kelas: Thief
> **Cabang:** `Jalur Lincah (Ranged / Speed)` | **Tingkat:** `Tier 2` | **Batas Level:** `Lv. 1 – 30`

Petualang licin yang hidup dari kelincahan, tipu daya, dan kemampuan mengambil kesempatan saat orang lain lengah.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Thief** |
| **Class ID Database** | `CID: 41` |
| **Tier Penguasaan** | `Tier 2` *(Level Cap: Lv. 30)* |
| **Promosi Dari** | `Scout` |
| **Promosi Lanjutan** | `Rogue` |
| **Peran Utama** | `Stealth Infiltrator & Resource Stealer` |
| **Pertumbuhan Stat Alami** | `+2 AGI, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **6** | **2** | **12** | **10** | **16** | **5** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 AGI, +1 DEX`
* **Kurva EXP Kelas:** `Tier 2` *(Batas Maksimum: Lv. 30)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `155` | `Base 50 + (VIT 5 * 15) + (STR 6 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `57` | `Base 20 + (VIT 5 * 5) + (STR 6 * 2)` *(Preserved antar battle)* |
| **ATK** | `27` | `(STR 6 * 2) + (DEX 12 * 0.5)` |
| **DEF** | `15` | `Base 5 + (VIT 5 * 1.5) + (STR 6 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `11` | `Base 5 + (INT 2 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `29` | `Base 5 + (AGI 16 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `87.4%` | `85% + (DEX 12 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `5.7%` | `2% + (AGI 16 * 0.2%) + (LUK 10 * 0.05%)` |
| **Critical Rate (CRI)** | `6.4%` | `3% + (DEX 12 * 0.2%) + (LUK 10 * 0.1%)` |
| **Critical Evasion (CEV)** | `2.0%` | `(LUK 10 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `154.2%` | `150% + (STR 6 * 0.3%) + (DEX 12 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.74%` | `3% + (AGI 16 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Dagger`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 2** | **Steal** | `P1: Single Target Finisher` | `Skill` / `None` | `8 SP` | 1 Musuh | *Non-Damage / Buff* | - | 📜 `Scroll: Steal` (`#567`) | Peluang mencuri item atau koin Saka dari musuh. |
| **Lv 10** | **Backstab** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `16 SP` | 1 Musuh | `a.atk * 2.2 - b.def * 0.3` | - | 📜 `Scroll: Backstab` (`#568`) | Tikaman dari belakang, damage x1.75 jika target Blind/Stealth. |
| **Lv 12** | **Mug** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `14 SP` | 1 Musuh | `a.atk * 1.5 - b.def * 0.3` | - | 📜 `Scroll: Mug` (`#569`) | Menyerang musuh sembari mencuri barang bawaannya. |
| **Lv 18** | **Smoke Bomb** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `16 SP` | Semua Musuh | *Non-Damage / Buff* | Blind (100%) | 📜 `Scroll: Smoke Bomb` (`#570`) | Melempar bom asap pekat -> Mengakibatkan Blind ke seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Scout ["Scout"] --> Current ["Thief (T2)"]
    Current --> Next_Rogue ["Rogue"]
```
