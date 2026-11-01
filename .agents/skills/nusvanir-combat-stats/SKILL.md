---
name: nusvanir-combat-stats
description: >-
  Gunakan AI Skill ini sebagai acuan wajib dan otoritatif untuk setiap kalkulasi,
  penyeimbangan (balancing), formula damage fisik/magis, penentuan stat dasar & turunan,
  perhitungan akurasi/evasi/kritikal/guard, serta mekanik pertarungan turn-based RPG
  di game Nusvanir (Tales of The Dark Time).
---

# ⚔️ AI Skill: Sistem Stat & Kalkulasi Tempur Nusvanir

Dokumen ini adalah **pedoman operasional resmi (AI Skill)** untuk agen kecerdasan buatan dan developer saat merancang, memvalidasi, menyeimbangkan, serta mengimplementasikan entitas (aktor, class, equipment, monster, boss) dan formula kalkulasi serangan/pertahanan pada game RPG *Turn-Based* Nusvanir (*Tales of The Dark Time*).

Aturan fundamental:
> **Setiap formula serangan, mitigasi pertahanan, dan stat turunan di Nusvanir WAJIB diturunkan secara deterministik dari 6 Base Stats dan melalui 8 langkah Damage Pipeline.**

---

## 1. Fondasi Enam Atribut Dasar (Base Stats)

Setiap entitas di dunia Nusvanir menggunakan 6 atribut dasar utama:

| Stat | Nama Lengkap | Peran Perhitungan Tempur & Desain |
| :---: | :--- | :--- |
| **STR** | *Strength* | • Faktor utama daya serang fisik melee (2x)<br>• Penambah kapasitas Max HP (+5 per poin)<br>• Penambah kapasitas Max SP (+2 per poin)<br>• Meningkatkan pengali *Critical Damage* (+0.3% per poin) |
| **INT** | *Intelligence* | • Faktor utama daya hancur sihir MAT (2x)<br>• Faktor utama pertahanan sihir MDF (1.2x)<br>• Penambah kapasitas Max MP (+8 per poin)<br>• Penambah regenerasi MP pasif per turn (+0.03% per poin) |
| **DEX** | *Dexterity* | • Faktor utama daya serang senjata *Ranged & Finesse* (2x)<br>• Penentu utama akurasi serangan HIT (+0.2% per poin)<br>• Penambah peluang kritikal CRI (+0.2% per poin)<br>• Bonus pengali *Critical Damage* (+0.2% per poin) |
| **LUK** | *Luck* | • Penentu peluang kritikal CRI (+0.1% per poin)<br>• Penentu mitigasi kritikal musuh CEV (+0.15% per poin)<br>• Penambah peluang menghindar sekunder EVA (+0.05% per poin) |
| **AGI** | *Agility* | • Penentu kecepatan akumulasi bar aksi (*Action Speed* / turn order di CTB/ATB, 1.5x)<br>• Penentu utama peluang menghindar EVA (+0.2% per poin)<br>• Penambah regenerasi alami SP per turn (+0.04% per poin) |
| **VIT** | *Vitality* | • Faktor utama pertahanan fisik DEF (1.5x)<br>• Penentu utama kapasitas darah Max HP (+15 per poin)<br>• Penentu utama kapasitas Max SP (+5 per poin)<br>• Meningkatkan efisiensi aksi bertahan (*Guard Efficiency*, +0.5% per poin)<br>• Penentu mitigasi kritikal musuh CEV (+0.1% per poin) & regenerasi HP (+0.03% per poin) |

### Mekanisme Dual-Level Karakter
1. **Base Level:**
   - Bersumber dari **Base EXP** (eksplorasi, quest, pertempuran).
   - Setiap naik 1 Base Level, pemain mendapat **3 Stat Points** bebas yang dialokasikan ke 6 Base Stats via modul `NUSV_StatSystem`.
   - Dapat di-reset 100% menggunakan item bertag `<Reset Stat Points>` atau plugin command `NUSVResetStats [actorId]`.
2. **Class Level ([NUSV_ClassLevel.js](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/Game%20Project/Tales%20of%20The%20Dark%20Time/js/plugins/NUSV_ClassLevel.js)):**
   - Bersumber dari **Class EXP** saat bertarung memakai Class aktif.
   - Progres level tersimpan permanen per class (tidak reset saat ganti class).
   - Batas Level Cap: **Tier 1 (Lv 1–10)**, **Tier 2 (Lv 1–30)**, **Tier 3 (Lv 1–40)**, **Tier 4 (Lv 1–50)**, **Tier 5 (Lv 1–60)**.
   - Memberikan *Fixed Stat Growth* alami dan membuka skill baru di database *Learnings*.

---

## 2. Kalkulasi Parameter Turunan (Derived Stats Engine)

Semua parameter di bawah ini dihitung deterministik oleh engine runtime:

### A. Sumber Daya Vital (HP, MP, SP)
$$\text{Max HP} = \text{Base Class HP} + (\text{VIT} \times 15) + (\text{STR} \times 5) + \text{Flat Equip HP}$$
$$\text{Max MP} = \text{Base Class MP} + (\text{INT} \times 8) + \text{Flat Equip MP}$$
$$\text{Max SP} = \text{Base SP (50)} + (\text{VIT} \times 5) + (\text{STR} \times 2) + \text{Flat Equip SP}$$

> [!IMPORTANT]
> **Aturan Stamina Points (SP):**
> 1. SP menggantikan TP standar RPG Maker.
> 2. Nilai Max SP berskala dinamis mengikuti stat fisik (bukan flat 100).
> 3. SP **Preserve** antar pertarungan (tidak diacak/reset ke 0 saat battle dimulai).
> 4. SP pulih penuh 100% bersamaan dengan HP dan MP pada event *Recover All* / Penginapan / Campfire.

### B. Serangan & Pertahanan (Offensive & Defensive Stats)
* **Serangan Fisik (ATK) - Senjata Melee Standar (Pedang, Kapak, Tombak, Gada):**
  $$\text{ATK} = \text{Base ATK} + (\text{STR} \times 2) + (\text{DEX} \times 0.5) + \text{Weapon ATK}$$
* **Serangan Fisik (ATK) - Senjata Ranged & Finesse (Busur ID:8, Crossbow ID:9, Belati ID:10, atau notetag `<Finesse>` / `<Ranged>`):**
  $$\text{ATK} = \text{Base ATK} + (\text{DEX} \times 2) + (\text{STR} \times 0.5) + \text{Weapon ATK}$$
* **Pertahanan Fisik (DEF):**
  $$\text{DEF} = \text{Base DEF} + (\text{VIT} \times 1.5) + (\text{STR} \times 0.5) + \text{Armor DEF}$$
* **Serangan Magis (MAT):**
  $$\text{MAT} = \text{Base MAT} + (\text{INT} \times 2) + \text{Equip MAT}$$
* **Pertahanan Magis (MDF):**
  $$\text{MDF} = \text{Base MDF} + (\text{INT} \times 1.2) + (\text{VIT} \times 0.8) + \text{Equip MDF}$$
* **Kecepatan Aksi / Inisiatif Giliran (Action Speed):**
  $$\text{Action Speed} = \text{Base AGI} + (\text{AGI} \times 1.5) + \text{Equip AGI}$$

### C. Parameter Presisi, Evasion, & Kritikal (X-Params & S-Params)
* **Hit Rate (HIT):**
  $$\text{HIT} = 0.85 + (\text{DEX} \times 0.002) + \text{Equip HIT} \quad [\text{Cap Maksimum: } 1.00 \text{ / } 100\%]$$
* **Evasion Rate (EVA):**
  $$\text{EVA} = 0.02 + (\text{AGI} \times 0.002) + (\text{LUK} \times 0.0005) + \text{Equip EVA} \quad [\text{Cap Maksimum: } 0.80 \text{ / } 80\%]$$
* **Critical Rate (CRI):**
  $$\text{CRI} = 0.03 + (\text{DEX} \times 0.002) + (\text{LUK} \times 0.001) + \text{Equip CRI} \quad [\text{Cap Maksimum: } 0.85 \text{ / } 85\%]$$
* **Critical Evasion (CEV):**
  $$\text{CEV} = (\text{LUK} \times 0.0015) + (\text{VIT} \times 0.001) + \text{Equip CEV}$$
* **Critical Damage Multiplier (CDMG):**
  $$\text{CDMG} = 1.5 + (\text{STR} \times 0.003) + (\text{DEX} \times 0.002) + \text{Equip CDMG} \quad [\text{Base: } 150\%]$$
* **Guard Efficiency (GRD):**
  $$\text{GRD} = 1.0 + (\text{VIT} \times 0.005) + \text{Equip GRD}$$

### D. Parameter Regenerasi Per Giliran
* **HP Regen (HRG):** $(\text{VIT} \times 0.0003) + \text{Equip HRG}$ *(0.03% HP per VIT)*
* **MP Regen (MRG):** $(\text{INT} \times 0.0003) + \text{Equip MRG}$ *(0.03% MP per INT)*
* **SP Regen (TRG):** $0.03 + (\text{AGI} \times 0.0004) + (\text{VIT} \times 0.0002) + \text{Equip TRG}$ *(Base 3% + bonus AGI & VIT)*

---

## 3. Pipa Resolusi Kerusakan (8-Step Damage Pipeline)

Setiap serangan (fisik maupun sihir) dieksekusi melalui urutan deterministik 8 langkah berikut untuk mencegah masalah kerusakan 0 (*zero damage issue*):

```mermaid
flowchart TD
    A["1. Hit Check (HIT vs Target EVA)"] -->|Hit Berhasil| B["2. Critical Check (CRI vs Target CEV)"]
    A -->|Meleset| Miss["Miss / Evaded (0 Damage)"]
    B --> C["3. Base Damage Resolution"]
    C --> D["4. Elemental Multiplier (0x, 0.5x, 1.0x, 2.0x)"]
    D --> E["5. State & Damage Reduction Modifiers (PDR / MDR)"]
    E --> F["6. Critical Multiplier (CDMG)"]
    F --> G["7. Guard Mitigation (GRD)"]
    G --> H["8. Variance RNG (±5%)"]
    H --> Result["Final Damage Diterima Target"]
```

### Langkah 1: Hit Check
Peluang mendaratnya serangan dihitung dari:
$$\text{Net Hit Chance} = \text{a.hit} - \text{b.eva}$$
Jika roll RNG $> \text{Net Hit Chance}$, serangan dinyatakan **Miss / Evaded** (0 damage).

### Langkah 2: Critical Check
Peluang serangan menghasilkan kritikal:
$$\text{Net Crit Chance} = \max(0, \text{a.cri} - \text{b.cev})$$

### Langkah 3: Base Damage Resolution
Mitigasi pertahanan menggunakan koefisien terkontrol:
* **Serangan Fisik Standar (Physical Damage):**
  $$\text{Base Damage} = \max\left(1, (\text{a.atk} \times \text{SkillMult}) - (\text{b.def} \times 0.75)\right)$$
* **Serangan Fisik Penetrasi Zirah (Armor Piercing):**
  $$\text{Base Damage} = \max\left(1, (\text{a.atk} \times \text{SkillMult}) - (\text{b.def} \times 0.25)\right)$$
* **Serangan Sihir (Magical Damage):**
  $$\text{Base Damage} = \max\left(1, (\text{a.mat} \times \text{SkillMult}) - (\text{b.mdf} \times 0.65)\right)$$
* **True Damage (Murni / Recoil / Kutukan):**
  $$\text{Base Damage} = \text{Nilai Flat} \text{ atau } (\text{a.mat} \times \text{SkillMult}) \quad [\text{Mengabaikan DEF & MDF}]$$

### Langkah 4: Modifikator Elemen (Elemental Affinity)
Dikalikan matriks afinitas elemen target ($0\times, 0.5\times, 1.0\times, 2.0\times$):
$$\text{Damage}_4 = \text{Base Damage} \times \text{ElementRate}$$

### Langkah 5: Modifikator Status & Pasif (PDR / MDR)
Dikalikan pengurang rasio buff/debuff zirah dan status pasif:
$$\text{Damage}_5 = \text{Damage}_4 \times \text{Target PDR (jika fisik) / MDR (jika sihir)}$$

### Langkah 6: Pengali Kritikal (Critical Multiplier)
Jika Langkah 2 berhasil memicu kritikal:
$$\text{Damage}_6 = \text{Damage}_5 \times \text{a.criticalMultiplier()}$$
*(Dengan $\text{criticalMultiplier()} = 1.5 + (\text{a.str} \times 0.003) + (\text{a.dex} \times 0.002) + \text{Equip CDMG}$)*

### Langkah 7: Mitigasi Bertahan (Guard Mitigation)
Jika target mengambil aksi Bertahan (*Guard*):
$$\text{Damage}_7 = \frac{\text{Damage}_6}{2 \times \text{b.grd}}$$
*(Dengan $\text{b.grd} = 1.0 + (\text{b.vit} \times 0.005) + \text{Equip GRD}$)*

### Langkah 8: Variansi Serangan (Variance RNG)
Rentang variasi acak dibatasi ketat pada $\pm 5\%$ agar hasil pertarungan dinamis tanpa merusak kalkulasi taktis pemain:
$$\text{Final Damage} = \text{round}\left(\text{Damage}_7 \times \text{random}(0.95, 1.05)\right)$$

---

## 4. Kecepatan Aksi & Modifikator Giliran (ATB/CTB)

Aliran giliran diatur oleh akumulasi **Action Speed** aktor yang diturunkan dari stat AGI:
$$\text{Action Speed} = \text{Base AGI} + (\text{AGI} \times 1.5) + \text{Equip AGI}$$

Saat battler memilih skill, kecepatan eksekusi dimodifikasi oleh `Speed Modifier`:

| Kategori Kecepatan | Modifier | Karakteristik & Contoh Skill |
| :--- | :---: | :--- |
| **Priority +4 (Instant Action)** | `+2000` | Memotong antrean aksi total tanpa jeda (Guard, Emergency Potion). |
| **Priority +3 (Reflex Action)**  | `+1500` | Manuver refleks tingkat tinggi (Shadow Step, Counter Stance). |
| **Priority +2 (High Priority)**  | `+1000` | Interupsi cepat (Interrupting Bash, Wind Ward). |
| **Priority +1 (Fast Action)**    | `+500`  | Manuver gesit bercooldown singkat (Quick Slash, Dart Throw). |
| **Standard Action**              | `0`     | Aksi bertarung umum. Murni mengikuti Action Speed aktor. |
| **Heavy / Cast Delay**           | `-200 s/d -600` | Serangan lambat atau mantra bertingkat (Crushing Hammer, Fireball). |
| **Grand Channelling**            | `-1000 s/d -2000`| Sihir bencana alam atau teknik pamungkas Apex (Meteor Swarm). |

---

## 5. Sistem Ancaman (Target Rate / TGR) & AI Musuh

Nilai kecenderungan musuh mengincar karakter diatur oleh TGR:
* **Tanker Fisik (Squire, Knight, Paladin):** `150% - 200% TGR`
* **Fighter / Brawler / Warrior:** `100% TGR` (Baseline)
* **Mage / Acolyte / Priest:** `75% - 85% TGR`
* **Scout / Rogue / Assassin:** `50% - 70% TGR`
* **Status Taunt/Provoke:** Mengatur TGR menjadi `1000%` selama 1–3 giliran.
* **Status Stealth/Camouflage:** Menurunkan TGR menjadi `10%` atau *Untargetable*.

---

## 6. Standar Notetag Runtime (Database Synchronization)

Setiap entri database RPG Maker MV wajib menggunakan notetag resmi berikut agar terbaca sempurna oleh engine [`NUSV_StatSystem.js`](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/Game%20Project/Tales%20of%20The%20Dark%20Time/js/plugins/NUSV_StatSystem.js):

### A. Pada Actor / Class:
```text
<Base STR: 12>
<Base INT: 8>
<Base DEX: 10>
<Base LUK: 10>
<Base AGI: 11>
<Base VIT: 12>
```

### B. Pada Weapon / Armor / State:
```text
<STR: +5>
<INT: -2>
<DEX: +3>
<LUK: +1>
<AGI: +4>
<VIT: +5>
<Max SP: +20>
<Critical Damage: +25%>
```
*Untuk senjata Finesse/Ranged di luar ID 8, 9, 10:* `<Finesse>` atau `<Ranged>`.

### C. Pada Item Pemulihan & Reset:
```text
<Reset Stat Points>
```

---

## 7. Checklist Verifikasi AI Saat Merancang Karakter / Musuh

Sebelum menetapkan angka atau merilis konfigurasi stat baru, agen AI wajib memvalidasi checklist ini:

- [ ] **Kepatuhan 6 Base Stats:** Seluruh parameter diturunkan dari 6 stat dasar (STR, INT, DEX, LUK, AGI, VIT) tanpa menambahkan stat arbitrer di luar sistem.
- [ ] **Pengecekan Tipe Senjata:** Pastikan senjata melee menggunakan kalkulasi STR-prioritas ($STR \times 2 + DEX \times 0.5$) dan senjata panah/belati menggunakan DEX-prioritas ($DEX \times 2 + STR \times 0.5$).
- [ ] **Validasi Formula Mitigasi:** Pastikan formula skill di database menggunakan standar `(a.atk * mult) - (b.def * 0.75)` untuk fisik atau `(a.mat * mult) - (b.mdf * 0.65)` untuk magis.
- [ ] **Verifikasi Parameter Cap:** Pastikan Hit Rate $\le 100\%$, Evasion Rate $\le 80\%$, dan Critical Rate $\le 85\%$.
- [ ] **SP Dinamis:** Pastikan tidak ada script atau skill yang mengunci Max SP aktor ke angka 100 kaku; selalu gunakan metode `battler.maxSp()` atau formula dinamis SP.
- [ ] **Integer Rounding:** Semua nilai akhir stat yang disimpan ke database harus bilangan bulat (*round/floor*), bukan desimal.

