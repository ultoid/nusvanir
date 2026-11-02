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
| **Pertumbuhan Stat Alami** | `+1.8 DEX, +1.4 AGI, +1.2 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **4** | **2** | **9** | **6** | **7** | **4** |
| **Grade Evaluasi** | **Grade C** | **Grade D** | **Grade A** | **Grade B** | **Grade B** | **Grade C** |
| **Growth Rate Alami** | `+0.8/Lv` | `+0.4/Lv` | `+1.8/Lv` | `+1.2/Lv` | `+1.4/Lv` | `+0.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 DEX, +1.4 AGI, +1.2 LUK`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `130` | `Base 50 + (VIT 4 * 15) + (STR 4 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `48` | `Base 20 + (VIT 4 * 5) + (STR 4 * 2)` *(Preserved antar battle)* |
| **ATK** | `20` | `(STR 4 * 2) + (DEX 9 * 0.5)` |
| **DEF** | `13` | `Base 5 + (VIT 4 * 1.5) + (STR 4 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `10` | `Base 5 + (INT 2 * 1.2) + (VIT 4 * 0.8)` |
| **Action Speed** | `15` | `Base 5 + (AGI 7 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.8%` | `85% + (DEX 9 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.7%` | `2% + (AGI 7 * 0.2%) + (LUK 6 * 0.05%)` |
| **Critical Rate (CRI)** | `5.4%` | `3% + (DEX 9 * 0.2%) + (LUK 6 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.3%` | `(LUK 6 * 0.15%) + (VIT 4 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.0%` | `150% + (STR 4 * 0.3%) + (DEX 9 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.0%` | `100% + (VIT 4 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.12%` | `VIT 4 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.36%` | `3% + (AGI 7 * 0.04%) + (VIT 4 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Long Bow`, `Crossbow`
* **Zirah & Pelindung:** `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Focus Energy** | `P1: Single Target Finisher` | `Skill` / `None` | `24 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Focus Energy` (`#556`) | Konsentrasi penuh: Serangan berikutnya dijamin Critical. |
| **Lv 6** | **Dead Eye Shot** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `36 SP` | 1 Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Dead Eye Shot` (`#557`) | Tembakan sniper mematikan ke titik vital, +40% Critical Rate. |
| **Lv 15** | **Ballista Impact** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Neutral` | `50 SP` | 1 Musuh | `a.atk * 5.2 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tembakan panah balista raksasa menghujam musuh. |
| **Lv 25** | **Tendon Sever** | `P3: Multi-Target AoE` | `Skill` / `Neutral` | `32 SP` | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Slow (100%) | 📜 `Scroll: Tendon Sever` (`#558`) | Memutus urat kaki musuh -> Mengakibatkan Slow berat. |
| **Lv 35** | **Storm of Arrows** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `42 SP` | Semua Musuh | `a.atk * 2.6 - b.def * 0.2` | - | 📜 `Scroll: Storm of Arrows` (`#559`) | Hujan panah beruntun mematikan ke seisi ruangan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Ranger ["Ranger"] --> Current ["Sniper (T4)"]
    Current --> Next_Windrunner ["Windrunner"]
```
