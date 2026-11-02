---
title: Dragoon
class_id: 9
tier: 4
branch: Jalur Fisik (Melee / Tank)
level_cap: 50
primary_role: Aerial Dragoon & High-Mobility Boss Killer
tags:
  - Class_Database
  - Tier_4
  - Fisik
---

# 🛡️ Database Kelas: Dragoon
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Prajurit tombak yang menguasai lompatan dan serangan dari atas, meniru keganasan makhluk bersayap dan naga.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Dragoon** |
| **Class ID Database** | `CID: 9` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Knight` |
| **Promosi Lanjutan** | `Sky Sovereign` |
| **Peran Utama** | `Aerial Dragoon & High-Mobility Boss Killer` |
| **Pertumbuhan Stat Alami** | `+1.8 STR, +1.6 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **9** | **2** | **4** | **2** | **8** | **6** |
| **Grade Evaluasi** | **Grade A** | **Grade D** | **Grade C** | **Grade D** | **Grade A** | **Grade B** |
| **Growth Rate Alami** | `+1.8/Lv` | `+0.4/Lv` | `+0.8/Lv` | `+0.4/Lv` | `+1.6/Lv` | `+1.2/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 STR, +1.6 AGI`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `185` | `Base 50 + (VIT 6 * 15) + (STR 9 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `68` | `Base 20 + (VIT 6 * 5) + (STR 9 * 2)` *(Preserved antar battle)* |
| **ATK** | `20` | `(STR 9 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `18` | `Base 5 + (VIT 6 * 1.5) + (STR 9 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `11` | `Base 5 + (INT 2 * 1.2) + (VIT 6 * 0.8)` |
| **Action Speed** | `17` | `Base 5 + (AGI 8 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.7%` | `2% + (AGI 8 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `4.0%` | `3% + (DEX 4 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 2 * 0.15%) + (VIT 6 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.5%` | `150% + (STR 9 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `103.0%` | `100% + (VIT 6 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.18%` | `VIT 6 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.44%` | `3% + (AGI 8 * 0.04%) + (VIT 6 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Spear`
* **Zirah & Pelindung:** `Heavy Armor`, `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Dragon Leap** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `30 SP` | 1 Musuh | `a.atk * 3.0 - b.def * 0.2` | - | 📜 `Scroll: Dragon Leap` (`#437`) | Melompat tinggi ke angkasa lalu menghujam dengan tombak naga. |
| **Lv 6** | **Draconic Thrust** | `P2: Utility / Buff / Stance` | `Skill` / `Neutral` | `24 SP` | 1 Musuh | `a.atk * 2.4 - b.def * 0.1` | - | 📜 `Scroll: Draconic Thrust` (`#438`) | Tikaman tombak naga menembus 35% DEF target. |
| **Lv 15** | **Dragon King Roar** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Fire` | `50 SP` | Semua Musuh | `a.atk * 4.5 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Raungan naga purba membakar seisi ruangan. |
| **Lv 25** | **Dragon Scale Guard** | `P3: Multi-Target AoE` | `Skill` / `None` | `20 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Scale Guard` (`#439`) | Sisik pelindung naga: Kebal efek status buruk + DEF +30%. |
| **Lv 35** | **Wyvern Dive** | `P4: Breaker / Status Infliction` | `Skill` / `Neutral` | `38 SP` | Semua Musuh | `a.atk * 2.5 - b.def * 0.2` | - | 📜 `Scroll: Wyvern Dive` (`#440`) | Hantaman menyelam dari langit menyapu seluruh musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Knight ["Knight"] --> Current ["Dragoon (T4)"]
    Current --> Next_Sky_Sovereign ["Sky Sovereign"]
```
