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
| **Pertumbuhan Stat Alami** | `+2 VIT, +1 STR, +1 DEX` per Job Level |


## 2. Parameter Pertumbuhan & Karakteristik (Turn-Based RPG)

### A. 6 Base Stats (Atribut Dasar Kelas)
| STR | INT | DEX | LUK | AGI | VIT |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **20** | **4** | **12** | **8** | **10** | **38** |

* **Pertumbuhan Stat Alami (Fixed Stat Growth per Class Level):** `+2 VIT, +1 STR, +1 DEX`
* **Kurva EXP Kelas:** `Tier 3` *(Batas Maksimum: Lv. 40)*

### B. Stat Turunan Awal (Baseline Derived Stats)
*Dihitung deterministik dari 6 Base Stats awal kelas menggunakan formula resmi dunia Nusvanir:*

#### 1. Sumber Daya Vital & Tempur Utama
| Parameter | Nilai Baseline | Formula / Perhitungan Resmi |
| :--- | :---: | :--- |
| **Max HP** | `720` | `Base 50 + (VIT 38 * 15) + (STR 20 * 5)` |
| **Max MP** | `52` | `Base 20 + (INT 4 * 8)` |
| **Max SP** | `250` | `Base 20 + (VIT 38 * 5) + (STR 20 * 2)` *(Preserved antar battle)* |
| **ATK** | `46` | `(STR 20 * 2) + (DEX 12 * 0.5)` |
| **DEF** | `72` | `Base 5 + (VIT 38 * 1.5) + (STR 20 * 0.5)` |
| **MAT** | `10` | `Base 2 + (INT 4 * 2)` |
| **MDF** | `39` | `Base 5 + (INT 4 * 1.2) + (VIT 38 * 0.8)` |
| **Action Speed** | `20` | `Base 5 + (AGI 10 * 1.5)` |

#### 2. Presisi, Kritikal & Regenerasi Giliran
| Parameter | Nilai (%) | Formula Perhitungan |
| :--- | :---: | :--- |
| **Hit Rate (HIT)** | `87.4%` | `85% + (DEX 12 * 0.2%)` (Cap 100%) |
| **Evasion Rate (EVA)** | `4.4%` | `2% + (AGI 10 * 0.2%) + (LUK 8 * 0.05%)` |
| **Critical Rate (CRI)** | `6.2%` | `3% + (DEX 12 * 0.2%) + (LUK 8 * 0.1%)` |
| **Critical Evasion (CEV)** | `5.0%` | `(LUK 8 * 0.15%) + (VIT 38 * 0.1%)` |
| **Critical Damage (CDMG)** | `158.4%` | `150% + (STR 20 * 0.3%) + (DEX 12 * 0.2%)` |
| **Guard Efficiency (GRD)** | `119.0%` | `100% + (VIT 38 * 0.5%)` |
| **HP Regen / Turn (HRG)** | `1.14%` | `VIT 38 * 0.03%` |
| **MP Regen / Turn (MRG)** | `0.12%` | `INT 4 * 0.03%` |
| **SP Regen / Turn (TRG)** | `4.16%` | `3% + (AGI 10 * 0.04%) + (VIT 38 * 0.02%)` |

### C. Karakteristik, Sasis & Peralatan
* **Senjata yang Dapat Digunakan:** `Sword`
* **Zirah & Pelindung:** `Heavy Armor`, `Heavy Shield`, `Basic Clothes`
* **Tipe Skill yang Dibuka (Skill Types):** `Skill`, `Ultimate`
* **Skill Pasif:** Aktif otomatis via plugin `YEP_AutoPassiveStates` berdasarkan traits kelas.

## 3. Daftar Lengkap Skill & Pembelajaran (Learnings)
*Seluruh skill di bawah otomatis terbuka saat mencapai Job Level yang ditentukan dan tetap tersimpan permanen saat berpindah kelas:*

| Level | Nama Skill | Pilar | Tipe / Elemen | Biaya | Target | Formula / Skala | Efek Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **Lv 20** | **Bastion Impact** | `P1: Single Target Finisher` | `Skill` / `Neutral` | `26 SP` | 1 Musuh | `(a.atk * 0.8 + a.def * 1.5) - b.def * 0.3` | Stun (100%) | 📜 `Scroll: Bastion Impact` (`#423`) | Hantaman benteng tameng skala DEF tinggi -> Mengakibatkan Stun. |
| **Lv 22** | **Knight's Challenge** | `P2: Utility / Buff / Stance` | `Skill` / `None` | `22 SP` | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Knight's Challenge` (`#424`) | Provokasi ksatria: Mengunci seluruh musuh (Taunt) + Self DEF +25%. |
| **Lv 25** | **Knight's Aegis** | `P3: Multi-Target AoE` | `Skill` / `None` | `28 SP` | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Knight's Aegis` (`#425`) | Perisai ksatria: Mengurangi seluruh damage diterima party -35%. |
| **Lv 28** | **Vanguard Intercept** | `P4: Breaker / Status Infliction` | `Skill` / `None` | `24 SP` | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Vanguard Intercept` (`#426`) | Pengalihan perlindungan: Mengalihkan serangan kawan + 30% Counter. |

---

## 4. Alur Evolusi & Percabangan Kelas
```mermaid
graph LR
    Parent_Squire ["Squire"] --> Current ["Knight (T3)"]
    Current --> Next_Dragoon ["Dragoon"]
    Current --> Next_Paladin ["Paladin"]
```
