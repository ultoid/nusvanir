---
title: Dragon Aspect
class_id: 38
tier: 5
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 60
primary_role: Primordial Dragon Awakening & Breath Aspect
tags:
  - Class_Database
  - Tier_5
  - Sihir
---

# 🛡️ Database Kelas: Dragon Aspect
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Pengguna kekuatan drakonik yang membangkitkan sifat dan daya naga hingga batas antara manusia dan Nagarasven menjadi samar.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Dragon Aspect** |
| **Class ID Database** | `CID: 38` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Primordial Dragon Awakening & Breath Aspect` |
| **Pertumbuhan Stat Alami** | `+1.8 INT, +1.6 STR, +1.6 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **8** | **9** | **5** | **4** | **4** | **8** |
| **Grade Evaluasi** | **Grade A** | **Grade A** | **Grade C** | **Grade C** | **Grade C** | **Grade A** |
| **Growth Rate Alami** | `+1.6/Lv` | `+1.8/Lv` | `+1.0/Lv` | `+0.8/Lv` | `+0.8/Lv` | `+1.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 INT, +1.6 STR, +1.6 VIT`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `210` | `Base 50 + (VIT 8 * 15) + (STR 8 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `76` | `Base 20 + (VIT 8 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `10` | `(STR 8 * 2) + (DEX 5 * 0.5)` |
| **DEF** | `21` | `Base 5 + (VIT 8 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `21` | `Base 5 + (INT 9 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `11` | `Base 5 + (AGI 4 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `86.0%` | `85% + (DEX 5 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.0%` | `2% + (AGI 4 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.4%` | `3% + (DEX 5 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.4%` | `(LUK 4 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.4%` | `150% + (STR 8 * 0.3%) + (DEX 5 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.32%` | `3% + (AGI 4 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Heavy Armor`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Draconic Roar** | `P1: Single Target Finisher` | `Black Magic` / `Fire` | `45 MP` | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Burn (100%) | 📜 `Scroll: Draconic Roar` (`#503`) | Raungan naga purba menyemburkan kobaran api -> Burn. |
| **Lv 8** | **Primordial Breath** | `P2: Utility / Buff / Stance` | `Black Magic` / `Electric` | `50 MP` | 1 Musuh | `a.mat * 4.2 - b.mdf * 0.1` | Paralyze (100%) | 📜 `Scroll: Primordial Breath` (`#504`) | Hembusan napas petir naga purba -> Paralyze. |
| **Lv 20** | **Breath of the Ancient Dragon** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Fire` | `85 MP` | Semua Musuh | `a.mat * 5.8 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Semburan nafas naga purba melahap alam semesta. |
| **Lv 32** | **Dragon Wings Ward** | `P3: Multi-Target AoE` | `Black Magic` / `None` | `40 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Wings Ward` (`#505`) | Sayap naga memayungi party: Mengurangi seluruh damage -35%. |
| **Lv 45** | **Draconic Awakening** | `P4: Breaker / Status Infliction` | `Black Magic` / `None` | `50 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Draconic Awakening` (`#506`) | Menjelma wujud naga: MAT & ATK +40% selama 3 turn. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Dragon Aspect (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
