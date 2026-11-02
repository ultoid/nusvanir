---
title: Cultist
class_id: 23
tier: 3
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 40
primary_role: Soul Sacrifice & Minion Summoner
tags:
  - Class_Database
  - Tier_3
  - Sihir
---

# 🛡️ Database Kelas: Cultist
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 3` | **Batas Level:** `Lv. 1 – 40`

Pengikut ajaran terlarang yang menukar batas moral dengan pengetahuan, ritual, dan kekuatan dari sumber yang berbahaya.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Cultist** |
| **Class ID Database** | `CID: 23` |
| **Tier Penguasaan** | `Tier 3` *(Level Cap: Lv. 40)* |
| **Promosi Dari** | `Occultist` |
| **Promosi Lanjutan** | `Necromancer` |
| **Peran Utama** | `Soul Sacrifice & Minion Summoner` |
| **Pertumbuhan Stat Alami** | `+1.4 INT, +1.4 LUK` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **2** | **7** | **4** | **7** | **2** | **3** |
| **Grade Evaluasi** | **Grade D** | **Grade B** | **Grade C** | **Grade B** | **Grade D** | **Grade D** |
| **Growth Rate Alami** | `+0.4/Lv` | `+1.4/Lv` | `+0.8/Lv` | `+1.4/Lv` | `+0.4/Lv` | `+0.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.4 INT, +1.4 LUK`
* **Kurva EXP & Batas Level:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `105` | `Base 50 + (VIT 3 * 15) + (STR 2 * 5)` |
| **Max MP** | `76` | `Base 20 + (INT 7 * 8)` |
| **Max SP** | `39` | `Base 20 + (VIT 3 * 5) + (STR 2 * 2)` *(Preserved antar battle)* |
| **ATK** | `4` | `(STR 2 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `10` | `Base 5 + (VIT 3 * 1.5) + (STR 2 * 0.5)` |
| **MAT** | `16` | `Base 2 + (INT 7 * 2)` |
| **MDF** | `15` | `Base 5 + (INT 7 * 1.2) + (VIT 3 * 0.8)` |
| **Action Speed** | `8` | `Base 5 + (AGI 2 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.8%` | `2% + (AGI 2 * 0.2%) + (LUK 7 * 0.05%)` |
| **Critical Rate (CRI)** | `4.5%` | `3% + (DEX 4 * 0.2%) + (LUK 7 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.4%` | `(LUK 7 * 0.15%) + (VIT 3 * 0.1%)` |
| **Critical Damage (CDMG)** | `151.4%` | `150% + (STR 2 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `101.5%` | `100% + (VIT 3 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.09%` | `VIT 3 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.21%` | `INT 7 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.14%` | `3% + (AGI 2 * 0.04%) + (VIT 3 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Curse of Doom** | `P1: Single Target Finisher` | `Black Magic` / `Dark` | `22 MP` | 1 Musuh | `a.mat * 2.2 - b.mdf * 0.2` | Curse (100%) | 📜 `Scroll: Curse of Doom` (`#534`) | Kutukan kebinasaan mutlak -> Mengakibatkan Curse. |
| **Lv 6** | **Blood Pact: Minion** | `P2: Utility / Buff / Stance` | `Summon` / `Dark` | `25 MP, 15% HP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Blood Pact: Minion` (`#535`) | Pakta darah: Korbankan 15% HP memanggil arwah kegelapan. |
| **Lv 12** | **Soul Siphon** | `P3: Multi-Target AoE` | `Black Magic` / `Dark` | `26 MP` | 1 Musuh | `a.mat * 2.4 - b.mdf * 0.2` | - | 📜 `Scroll: Soul Siphon` (`#536`) | Menghisap jiwa: Mengembalikan 60% damage dealt ke HP. |
| **Lv 22** | **Shadow Miasma** | `P4: Breaker / Status Infliction` | `Black Magic` / `Dark` | `32 MP` | Semua Musuh | `a.mat * 1.8 - b.mdf * 0.2` | Poison (100%) | 📜 `Scroll: Shadow Miasma` (`#537`) | Kabut racun gelap -> Mengakibatkan Poison & Blind. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Occultist ["Occultist"] --> Current ["Cultist (T3)"]
    Current --> Next_Necromancer ["Necromancer"]
```
