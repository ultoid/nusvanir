---
title: Knight
class_id: 6
tier: 3
branch: Jalur Fisik (Melee / Tank)
level_cap: 40
primary_role: Fortress Defender & Counter Protector
tags:
  - Class_Database
  - Tier_3
  - Fisik
---

# 🛡️ Database Kelas: Knight
> **Cabang:** `Jalur Fisik (Melee / Tank)` | **Tingkat:** `Tier 3` | **Batas Level:** `Lv. 1 – 40`

Kesatria terlatih yang menjunjung sumpah, kehormatan, dan kewajiban untuk berdiri teguh di hadapan ancaman.

---

## 1. Profil & Identitas Peran
| Atribut Kelas | Rincian / Status Resmi |
| :--- | :--- |
| **Nama Resmi** | **Knight** |
| **Class ID Database** | `CID: 6` |
| **Tier Penguasaan** | `Tier 3` *(Level Cap: Lv. 40)* |
| **Promosi Dari** | `Squire` |
| **Promosi Lanjutan** | `Dragoon, Paladin` |
| **Peran Utama** | `Fortress Defender & Counter Protector` |
| **Pertumbuhan Stat Alami** | `+1.6 VIT, +1.2 STR` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. Class Stat Aptitude Rating & 6 Base Stats (Skala 1 – 10)
| Parameter | STR | INT | DEX | LUK | AGI | VIT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stat Aptitude (1–10)** | **6** | **2** | **3** | **2** | **3** | **8** |
| **Grade Evaluasi** | **Grade B** | **Grade D** | **Grade D** | **Grade D** | **Grade D** | **Grade A** |
| **Growth Rate Alami** | `+1.2/Lv` | `+0.4/Lv` | `+0.6/Lv` | `+0.4/Lv` | `+0.6/Lv` | `+1.6/Lv` |

* **Fokus Pertumbuhan Stat Alami:** `+1.6 VIT, +1.2 STR`
* **Kurva EXP & Batas Level:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `200` | `Base 50 + (VIT 8 * 15) + (STR 6 * 5)` |
| **Max MP** | `36` | `Base 20 + (INT 2 * 8)` |
| **Max SP** | `72` | `Base 20 + (VIT 8 * 5) + (STR 6 * 2)` *(Preserved antar battle)* |
| **ATK** | `13` | `(STR 6 * 2) + (DEX 3 * 0.5)` |
| **DEF** | `20` | `Base 5 + (VIT 8 * 1.5) + (STR 6 * 0.5)` |
| **MAT** | `6` | `Base 2 + (INT 2 * 2)` |
| **MDF** | `13` | `Base 5 + (INT 2 * 1.2) + (VIT 8 * 0.8)` |
| **Action Speed** | `9` | `Base 5 + (AGI 3 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `85.6%` | `85% + (DEX 3 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `2.7%` | `2% + (AGI 3 * 0.2%) + (LUK 2 * 0.05%)` |
| **Critical Rate (CRI)** | `3.8%` | `3% + (DEX 3 * 0.2%) + (LUK 2 * 0.1%)` |
| **Critical Evasion (CEV)** | `1.1%` | `(LUK 2 * 0.15%) + (VIT 8 * 0.1%)` |
| **Critical Damage (CDMG)** | `152.4%` | `150% + (STR 6 * 0.3%) + (DEX 3 * 0.2%)` |
| **Guard Efficiency (GRD)** | `104.0%` | `100% + (VIT 8 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `0.24%` | `VIT 8 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.06%` | `INT 2 * 0.03%` |
| **SP Regen / Turn (TRG)** | `3.28%` | `3% + (AGI 3 * 0.04%) + (VIT 8 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`
* **Zirah & Pelindung:** `Heavy Armor`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 1** | **Bastion Impact** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `26 SP` | 1 Musuh | `(a.atk * 0.8 + a.def * 1.5) - b.def * 0.3` | Stun (100%) | 📜 `Scroll: Bastion Impact` (`#423`) | Hantaman benteng tameng skala DEF tinggi -> Mengakibatkan Stun. |
| **Lv 6** | **Knight's Challenge** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `22 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Knight's Challenge` (`#424`) | Provokasi ksatria: Mengunci seluruh musuh (Taunt) + Self DEF +25%. |
| **Lv 12** | **Knight's Aegis** | `P3: Multi-Target AoE` | `Skill` / `None` | `28 SP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Knight's Aegis` (`#425`) | Perisai ksatria: Mengurangi seluruh damage diterima party -35%. |
| **Lv 22** | **Vanguard Intercept** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `24 SP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Vanguard Intercept` (`#426`) | Pengalihan perlindungan: Mengalihkan serangan kawan + 30% Counter. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Squire ["Squire"] --> Current ["Knight (T3)"]
    Current --> Next_Dragoon ["Dragoon"]
    Current --> Next_Paladin ["Paladin"]
```
