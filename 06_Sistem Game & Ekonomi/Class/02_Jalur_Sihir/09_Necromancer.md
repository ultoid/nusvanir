---
title: Necromancer
class_id: 33
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Undead Commander & Corpse Explosion Necromancer
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Necromancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir kematian yang mempelajari jiwa, jasad, dan ikatan antara kehidupan serta dunia setelah kematian.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Necromancer** |
| **Class ID Database** | `CID: 33` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Cultist` |
| **Promosi Lanjutan** | `Warlock` |
| **Peran Utama** | `Undead Commander & Corpse Explosion Necromancer` |
| **Pertumbuhan Stat Alami** | `+1.8 INT, +1.6 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **9** | **4** | **8** | **3** | **5** |
| **Grade Evaluasi** | **Grade D** | **Grade A** | **Grade C** | **Grade A** | **Grade D** | **Grade C** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.8/Lv` | `+0.8/Lv` | `+1.6/Lv` | `+0.6/Lv` | `+1.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 INT, +1.6 LUK`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `135` | `Base 50 + (VIT 5 * 15) + (STR 2 * 5)` |
| **Max MP** | `92` | `Base 20 + (INT 9 * 8)` |
| **Max SP** | `49` | `Base 20 + (VIT 5 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `4` | `(STR 2 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `13` | `Base 5 + (VIT 5 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `20` | `Base 2 + (INT 9 * 2)` |
| **MDF** | `19` | `Base 5 + (INT 9 * 1.2) + (VIT 5 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `3.0%` | `2% + (AGI 3 * 0.2%) + (LUK 8 * 0.05%)` |
| **Critical Rate (CRI)** | `4.6%` | `3% + (DEX 4 * 0.2%) + (LUK 8 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.7%` | `(LUK 8 * 0.15%) + (VIT 5 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.4%` | `150% + (STR 2 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `102.5%` | `100% + (VIT 5 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.15%` | `VIT 5 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.27%` | `INT 9 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.22%` | `3% + (AGI 3 * 0.04%) + (VIT 5 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Malice Affliction** | `P1: Single Target Finisher` | `Black Magic` / `Dark` | `36 MP` | Semua Musuh | `a.mat * 2.4 - b.mdf * 0.2` | Curse (100%) | 📜 `Scroll: Malice Affliction` (`#538`) | Kutukan massal -> Mengakibatkan Curse ke seluruh musuh! |
| **Lv 6** | **Abyssal Harvest** | `P2: Utility / Buff / Stance` | `Black Magic` / `Dark` | `40 MP` | 1 Musuh | `a.mat * 3.4 - b.mdf * 0.1` | - | 📜 `Scroll: Abyssal Harvest` (`#539`) | Memanen nyawa musuh dengan lifesteal dahsyat. |
| **Lv 15** | **Blood Pact: Commander** | `P3: Multi-Target AoE` | `Summon` / `Dark` | `40 MP, 20% HP` | 1 Musuh | `a.mat * 3.5 - b.mdf * 0.1` | - | 📜 `Scroll: Blood Pact: Commander` (`#540`) | Pakta darah: Korbankan 20% HP memanggil Jenderal Iblis. |
| **Lv 25** | **Corpse Explosion** | `P4: Breaker / Status Infliction` | `Black Magic` / `Dark` | `45 MP` | Semua Musuh | `a.mat * 3.0 - b.mdf * 0.1` | - | 📜 `Scroll: Corpse Explosion` (`#541`) | Meledakkan energi mayat menghancurkan formasi lawan. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Cultist ["Cultist"] --> Current ["Necromancer (T4)"]
    Current --> Next_Warlock ["Warlock"]
```
