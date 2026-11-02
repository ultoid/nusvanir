---
title: Elementalist - Ferromancer
class_id: 30
tier: 4
branch: Jalur Sihir (Arcane / Elemen)
level_cap: 50
primary_role: Metal Shard & Armored Battle Caster
tags:
  - Class_Database
  - Tier_4
  - Sihir
---

# 🛡️ Database Kelas: Elementalist - Ferromancer
> **Cabang:** `Jalur Sihir (Arcane / Elemen)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Penyihir unsur logam yang mampu memengaruhi besi, baja, dan logam lain melalui kendali mana yang terlatih.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Elementalist - Ferromancer** |
| **Class ID Database** | `CID: 30` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Mage` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Metal Shard & Armored Battle Caster` |
| **Pertumbuhan Stat Alami** | `+2 INT, +2 VIT, +1 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **18** | **52** | **20** | **14** | **16** | **40** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 INT, +2 VIT, +1 STR`
* **Kurva EXP Kelas:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `740` | `Base 50 + (VIT 40 * 15) + (STR 18 * 5)` |
| **Max MP** | `436` | `Base 20 + (INT 52 * 8)` |
| **Max SP** | `256` | `Base 20 + (VIT 40 * 5) + (STR 18 * 2)` *(Preserved antar battle)* |
| **ATK** | `28` | `(STR 18 * 2) + (DEX 20 * 0.5)` |
| **DEF** | `74` | `Base 5 + (VIT 40 * 1.5) + (STR 18 * 0.5)` |
| **MAT** | `106` | `Base 2 + (INT 52 * 2)` |
| **MDF** | `99` | `Base 5 + (INT 52 * 1.2) + (VIT 40 * 0.8)` |
| **Action Speed** | `29` | `Base 5 + (AGI 16 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `89.0%` | `85% + (DEX 20 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `5.9%` | `2% + (AGI 16 * 0.2%) + (LUK 14 * 0.05%)` |
| **Critical Rate (CRI)** | `8.4%` | `3% + (DEX 20 * 0.2%) + (LUK 14 * 0.1%)` |
| **Critical Evasion (CEV)** | `6.1%` | `(LUK 14 * 0.15%) + (VIT 40 * 0.1%)` |
| **Critical Damage (CDMG)** | `159.4%` | `150% + (STR 18 * 0.3%) + (DEX 20 * 0.2%)` |
| **Guard Efficiency (GRD)** | `120.0%` | `100% + (VIT 40 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.20%` | `VIT 40 * 0.03%` |
| **MP Regen / Turn (MRG)** | `1.56%` | `INT 52 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.44%` | `3% + (AGI 16 * 0.04%) + (VIT 40 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Staff`, `Rune`
* **Zirah & Pelindung:** `Magic Robe`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 40** | **Iron Spikes** | `P1: Single Target Finisher` | `Black Magic` / `Steel` | `42 MP` | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | Bleed (100%) | 📜 `Scroll: Iron Spikes` (`#494`) | Paku baja cair menusuk musuh -> Mengakibatkan Bleed. |
| **Lv 42** | **Magnetic Repulsion** | `P2: Utility / Buff / Stance` | `Black Magic` / `Steel` | `30 MP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Magnetic Repulsion` (`#495`) | Tolakan magnetis: Evasion terhadap serangan fisik +40%. |
| **Lv 45** | **Steel Fortress** | `P3: Multi-Target AoE` | `Black Magic` / `Steel` | `35 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Steel Fortress` (`#496`) | Benteng baja eter: Meredam 35% physical damage party. |
| **Lv 48** | **Polar Collision** | `P4: Breaker / Status Infliction` | `Black Magic` / `Steel` | `55 MP` | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Polar Collision` (`#497`) | Tubrukan kutub magnet meluluhlantakkan struktur armor musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Mage ["Mage"] --> Current ["Elementalist - Ferromancer (T4)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
