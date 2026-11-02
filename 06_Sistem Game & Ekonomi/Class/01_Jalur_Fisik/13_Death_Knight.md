---
title: Death Knight
class_id: 13
tier: 5
branch: Jalur Fisik (Melee / Tank)
level_cap: 60
primary_role: Dark Bastion & Soul Siphon Dread Knight
tags:
  - Class_Database
  - Tier_5
  - Fisik
---

# 🛡️ Database Kelas: Death Knight
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 5` | **Batas Level:** `Lv. 1 – 60`

Kesatria kelam yang membawa jejak kematian dalam zirah dan senjatanya, ditakuti bahkan oleh sesama prajurit.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Death Knight** |
| **Class ID Database** | `CID: 13` |
| **Tier Penguasaan** | `Tier 5` *(Level Cap: Lv. 60)* |
| **Promosi Dari** | `Paladin` |
| **Promosi Lanjutan** | `—` |
| **Peran Utama** | `Dark Bastion & Soul Siphon Dread Knight` |
| **Pertumbuhan Stat Alami** | `+2.0 VIT, +1.6 STR, +1.2 INT` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **8** | **6** | **4** | **4** | **3** | **10** |
| **Grade Evaluasi** | **Grade A** | **Grade B** | **Grade C** | **Grade C** | **Grade D** | **Grade S** |
| **Growth Rate Alami** | `+1.6/Lv` | `+1.2/Lv` | `+0.8/Lv` | `+0.8/Lv` | `+0.6/Lv` | `+2.0/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+2.0 VIT, +1.6 STR, +1.2 INT`
* **Kurva EXP & Batas Level:** `Tier 5` *(Batas Maksimum: Lv. 60)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `240` | `Base 50 + (VIT 10 * 15) + (STR 8 * 5)` |
| **Max MP** | `68` | `Base 20 + (INT 6 * 8)` |
| **Max SP** | `86` | `Base 20 + (VIT 10 * 5) + (STR 8 * 2)` *(Preserved antar battle)* |
| **ATK** | `18` | `(STR 8 * 2) + (DEX 4 * 0.5)` |
| **DEF** | `24` | `Base 5 + (VIT 10 * 1.5) + (STR 8 * 0.5)` |
| **MAT** | `14` | `Base 2 + (INT 6 * 2)` |
| **MDF** | `20` | `Base 5 + (INT 6 * 1.2) + (VIT 10 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.8%` | `85% + (DEX 4 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.8%` | `2% + (AGI 3 * 0.2%) + (LUK 4 * 0.05%)` |
| **Critical Rate (CRI)** | `4.2%` | `3% + (DEX 4 * 0.2%) + (LUK 4 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.6%` | `(LUK 4 * 0.15%) + (VIT 10 * 0.1%)` |
| **Critical Damage (CDMG)** | `153.2%` | `150% + (STR 8 * 0.3%) + (DEX 4 * 0.2%)` |
| **Guard Efficiency (GRD)** | `105.0%` | `100% + (VIT 10 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.30%` | `VIT 10 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.18%` | `INT 6 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.32%` | `3% + (AGI 3 * 0.04%) + (VIT 10 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`, `Long Sword`
* **Zirah & Pelindung:** `Heavy Armor`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Black Magic`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Abyssal Smite** | `P1: Single Target Finisher` | `Skill` / `Dark` | `20 MP, 35 SP` | 1 Musuh | `a.atk * 3.5 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan kegelapan abadi menguras darah lawan. |
| **Lv 8** | **Dread Provocation** | `P2: Utility / Buff / Stance` | `Skill` / `Dark` | `20 MP, 25 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Dread Provocation` (`#434`) | Aura teror jurang: Taunt seluruh musuh + Kurangi ATK musuh -20%. |
| **Lv 20** | **Apocalypse Unholy Wall** | `P5: Jurus Pamungkas (Ultimate)` | `Ultimate` / `Dark` | `45 MP, 55 SP` | Semua Musuh | `a.atk * 4.8 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tembok keputusasaan menelan seisi medan pertempuran. |
| **Lv 32** | **Dark Bastion** | `P3: Multi-Target AoE` | `Skill` / `Dark` | `30 MP, 20 SP` | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dark Bastion` (`#435`) | Benteng kegelapan: Menyerap 40% incoming damage menjadi HP. |
| **Lv 45** | **Soul Harvest Strike** | `P4: Breaker / Status Infliction` | `Skill` / `Dark` | `25 MP, 30 SP` | 1 Musuh | `a.atk * 3.0 - b.def * 0.2` | - | 📜 `Scroll: Soul Harvest Strike` (`#436`) | Memanen jiwa musuh: Memulihkan 50% damage dealt menjadi HP. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Paladin ["Paladin"] --> Current ["Death Knight (T5)"]
    Current --> MaxMastery ["Penguasaan Tertinggi (Mastery)"]
```
