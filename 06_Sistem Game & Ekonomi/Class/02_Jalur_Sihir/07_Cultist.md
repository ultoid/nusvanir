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
| **Pertumbuhan Stat Alami** | `+2 INT, +1 LUK, +1 VIT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **4** | **34** | **14** | **20** | **10** | **14** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +1 LUK, +1 VIT`
* **Kurva EXP Kelas:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `280` | `Base 50 + (VIT 14 * 15) + (STR 4 * 5)` |
| **Max MP** | `292` | `Base 20 + (INT 34 * 8)` |
| **Max SP** | `98` | `Base 20 + (VIT 14 * 5) + (STR 4 * 2)` *(Preserved antar battle)* |
| **ATK** | `11` | `(STR 4 * 2) + (DEX 14 * 0.5)` |
| **DEF** | `28` | `Base 5 + (VIT 14 * 1.5) + (STR 4 * 0.5)` |
| **MAT** | `70` | `Base 2 + (INT 34 * 2)` |
| **MDF** | `56` | `Base 5 + (INT 34 * 1.2) + (VIT 14 * 0.8)` |
| **Action Speed** | `20` | `Base 5 + (AGI 10 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `87.8%` | `85% + (DEX 14 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `5.0%` | `2% + (AGI 10 * 0.2%) + (LUK 20 * 0.05%)` |
| **Critical Rate (CRI)** | `7.8%` | `3% + (DEX 14 * 0.2%) + (LUK 20 * 0.1%)` |
| **Critical Evasion (CEV)** | `4.4%` | `(LUK 20 * 0.15%) + (VIT 14 * 0.1%)` |
| **Critical Damage (CDMG)** | `154.0%` | `150% + (STR 4 * 0.3%) + (DEX 14 * 0.2%)` |
| **Guard Efficiency (GRD)** | `107.0%` | `100% + (VIT 14 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.42%` | `VIT 14 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.02%` | `INT 34 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.68%` | `3% + (AGI 10 * 0.04%) + (VIT 14 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Summon`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 18** | **Curse of Doom** | `P1: Single Target Finisher` | `Black Magic` / `Dark` | `22 MP` | 1 Musuh | `a.mat * 2.2 - b.mdf * 0.2` | Curse (100%) | 📜 `Scroll: Curse of Doom` (`#534`) | Kutukan kebinasaan mutlak -> Mengakibatkan Curse. |
| **Lv 20** | **Blood Pact: Minion** | `P2: Utility / Buff / Stance` | `Summon` / `Dark` | `25 MP, 15% HP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Blood Pact: Minion` (`#535`) | Pakta darah: Korbankan 15% HP memanggil arwah kegelapan. |
| **Lv 22** | **Soul Siphon** | `P3: Multi-Target AoE` | `Black Magic` / `Dark` | `26 MP` | 1 Musuh | `a.mat * 2.4 - b.mdf * 0.2` | - | 📜 `Scroll: Soul Siphon` (`#536`) | Menghisap jiwa: Mengembalikan 60% damage dealt ke HP. |
| **Lv 25** | **Shadow Miasma** | `P4: Breaker / Status Infliction` | `Black Magic` / `Dark` | `32 MP` | Semua Musuh | `a.mat * 1.8 - b.mdf * 0.2` | Poison (100%) | 📜 `Scroll: Shadow Miasma` (`#537`) | Kabut racun gelap -> Mengakibatkan Poison & Blind. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Occultist ["Occultist"] --> Current ["Cultist (T3)"]
    Current --> Next_Necromancer ["Necromancer"]
```
