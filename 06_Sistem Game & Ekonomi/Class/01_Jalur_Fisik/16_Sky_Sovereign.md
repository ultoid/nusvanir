---
title: Sky Sovereign
class_id: 16
tier: 5
branch: Jalur Fisik (Melee / Tank)
level_cap: 60
primary_role: Sky Conqueror & Celestial Skystrike Sovereign
tags:
  - Class_Database
  - Tier_5
  - Fisik
---

# 🛡️ Database Kelas: Sky Sovereign
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Ahli tombak legendaris yang menguasai langit dan medan tinggi seolah keduanya merupakan bagian dari tubuhnya sendiri.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Sky Sovereign** |
| **Class ID Database** | `CID: 16` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Dragoon` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Sky Conqueror & Celestial Skystrike Sovereign` |
| **Pertumbuhan Stat Alami** | `+2.0 STR, +1.8 AGI` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **10** | **2** | **6** | **3** | **9** | **5** |
| **Grade Evaluasi** | **Grade S** | **Grade D** | **Grade B** | **Grade D** | **Grade A** | **Grade C** |
| **Growth Rate Alami** | `+2.0/Lv` | `+0.4/Lv` | `+1.2/Lv` | `+0.6/Lv` | `+1.8/Lv` | `+1.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 STR, +1.8 AGI`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `175` | `Base 50 + (VIT 5 * 15) + (STR 10 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `65` | `Base 20 + (VIT 5 * 5) + (STR 10 * 2)` *(Preserved antar battle)* |
| **ATK** | `23` | `(STR 10 * 2) + (DEX 6 * 0.5)` |
| **DEF** | `17` | `Base 5 + (VIT 5 * 1.5) + (STR 10 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `11` | `Base 5 + (INT 2 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `18` | `Base 5 + (AGI 9 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.2%` | `85% + (DEX 6 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.9%` | `2% + (AGI 9 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.5%` | `3% + (DEX 6 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `0.9%` | `(LUK 3 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `154.2%` | `150% + (STR 10 * 0.3%) + (DEX 6 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.46%` | `3% + (AGI 9 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Spear`
* **Zirah & Pelindung:** `Heavy Armor`, `Light Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Celestial Skystrike** | `P1: Single Target Finisher` | `Skill` / `Air` | `45 SP` | 1 Musuh | `a.atk * 4.2 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tikaman tombak cakrawala dari atas awan. |
| **Lv 8** | **Gale Impalement** | `P2: Utility / Buff / Stance` | `Skill` / `Air` | `38 SP` | 1 Musuh | `a.atk * 3.4 - b.def * 0.05` | - | 📜 `Scroll: Gale Impalement` (`#441`) | Hembusan badai menusuk menembus 50% DEF lawan. |
| **Lv 20** | **Heavenly Dragon Descent** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Air` | `60 SP` | Semua Musuh | `a.atk * 5.8 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Turunnya naga kayangan meremukkan daratan. |
| **Lv 32** | **Sovereign Dive** | `P3: Multi-Target AoE` | `Skill` / `Air` | `50 SP` | Semua Musuh | `a.atk * 3.5 - b.def * 0.15` | - | 📜 `Scroll: Sovereign Dive` (`#442`) | Menukik dari langit laksana petir menyapu seluruh musuh. |
| **Lv 45** | **Dragon King Awakening** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `35 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon King Awakening` (`#443`) | Kebangkitan raja langit: Kecepatan (AGI) +40% dan Critical +30%. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Dragoon ["Dragoon"] --> Current ["Sky Sovereign (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
