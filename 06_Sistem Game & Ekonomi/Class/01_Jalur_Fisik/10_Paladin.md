---
title: Paladin
class_id: 10
tier: 4
branch: Jalur Fisik (Melee / Tank)
level_cap: 50
primary_role: Holy Guardian & Defensive Fortress
tags:
  - Class_Database
  - Tier_4
  - Fisik
---

# 🛡️ Database Kelas: Paladin
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 4` | **Batas Level:** `Lv. 1 – 50`

Kesatria suci yang memadukan kekuatan senjata dengan keyakinan, sumpah, dan perlindungan terhadap mereka yang lemah.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Paladin** |
| **Class ID Database** | `CID: 10` |
| **Tier Penguasaan** | `Tier 4` *(Level Cap: Lv. 50)* |
| **Promosi Dari** | `Knight` |
| **Promosi Lanjutan** | `Death Knight, Holy Knight` |
| **Peran Utama** | `Holy Guardian & Defensive Fortress` |
| **Pertumbuhan Stat Alami** | `+1.8 VIT, +1.4 STR, +1.0 INT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **7** | **5** | **4** | **3** | **3** | **9** |
| **Grade Evaluasi** | **Grade B** | **Grade C** | **Grade C** | **Grade D** | **Grade D** | **Grade A** |
| **Growth Rate Alami** | `+1.4/Lv` | `+1.0/Lv` | `+0.8/Lv` | `+0.6/Lv` | `+0.6/Lv` | `+1.8/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.8 VIT, +1.4 STR, +1.0 INT`
* **Kurva EXP & Batas Level:** `Tier 4` *(Batas Maksimum: Lv. 50)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `220` | `Base 50 + (VIT 9 * 15) + (STR 7 * 5)` |
| **Max MP** | `60` | `Base 20 + (INT 5 * 8)` |
| **Max SP** | `79` | `Base 20 + (VIT 9 * 5) + (STR 7 * 2)` *(Preserved antar battle)* |
| **ATK** | `16` | `(STR 7 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `21` | `Base 5 + (VIT 9 * 1.5) + (STR 7 * 0.5)` |
| **MAT** | `12` | `Base 2 + (INT 5 * 2)` |
| **MDF** | `18` | `Base 5 + (INT 5 * 1.2) + (VIT 9 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.8%` | `2% + (AGI 3 * 0.2%) + (LUK 3 * 0.05%)` |
| **Critical Rate (CRI)** | `4.1%` | `3% + (DEX 4 * 0.2%) + (LUK 3 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.4%` | `(LUK 3 * 0.15%) + (VIT 9 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.9%` | `150% + (STR 7 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.5%` | `100% + (VIT 9 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.27%` | `VIT 9 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.15%` | `INT 5 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.30%` | `3% + (AGI 3 * 0.04%) + (VIT 9 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`
* **Zirah & Pelindung:** `Heavy Armor`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Aegis Smite** | `P1: Single Target Finisher` | `Skill` / `Holy` | `10 MP, 30 SP` | 1 Musuh | `(a.atk * 0.9 + a.def * 1.8) - b.def * 0.2` | Stun (100%) | 📜 `Scroll: Aegis Smite` (`#427`) | Hantaman suci tameng cahaya -> Mengakibatkan Stun. |
| **Lv 6** | **Divine Provocation** | `P2: Utility / Buff / Stance` | `Skill` / `Holy` | `15 MP, 20 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Divine Provocation` (`#428`) | Provokasi ilahi: Taunt seluruh musuh + Party menerima damage -20%. |
| **Lv 15** | **Garuda's Judgment** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Holy` | `30 MP, 50 SP` | Semua Musuh | `(a.def + a.mdf) * 3.5` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Sayap Garuda memayungi party, imun damage 1 turn + heal. |
| **Lv 25** | **Bulwark of Light** | `P3: Multi-Target AoE` | `Skill` / `Holy` | `25 MP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Bulwark of Light` (`#429`) | Kubah cahaya suci: Melindungi seluruh party dari bahaya maut. |
| **Lv 35** | **Aegis Retribution** | `P4: Breaker / Status Infliction` | `Skill` / `Holy` | `15 MP, 25 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Aegis Retribution` (`#430`) | Pembalasan perisai: Memantulkan 30% damage fisik kembali ke musuh. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Knight ["Knight"] --> Current ["Paladin (T4)"]
    Current --> Next_Death_Knight ["Death Knight"]
    Current --> Next_Holy_Knight ["Holy Knight"]
```
