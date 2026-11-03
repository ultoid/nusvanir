---
title: Kamus_State_&_Status_Efek
tags:
  - Sistem_Game_Ekonomi
  - Combat_Engine
  - States_Database
  - Status_Effects
  - Turn_Based_RPG
---

# 📜 Kamus Status Efek & State Tempur Nusvanir

> **Arsitektur State Sederhana, Intuitif, dan Terstruktur (Model Turn-Based JRPG / Pokémon-Style)**

Dokumen ini adalah **kodifikasi resmi seluruh State, Status Efek, Buff/Debuff Stat Stages, Stance Tempur, serta Pasif Ras & Kelas** dalam game RPG *Tales of The Dark Time* (Nusvanir).
Seluruh state telah disederhanakan dan dipadatkan menjadi **109 State Terstruktur** agar mudah dipahami oleh pemain, tanpa *bloatware* atau state redundant yang membebani memori.

---

## 🧭 1. Arsitektur & Filosofi Desain State Tempur

### A. Eliminasi State Bloat & Adopsi Sistem Universal
Sebelum pembaruan ini, database memiliki lebih dari 275 entri state yang tumpang tindih dan membingungkan. Sistem kini dirampingkan mengikuti prinsip **konsistensi universal ala Pokémon / classic JRPG**:
1. **Status Ailments Pokok (ID 1–20):** Kondisi abnormal klasik (Death, Defend, Poison, Burn, Bleed, Paralyze, Sleep, Confuse, Curse, Stun, Slow, Freeze, Blind, Fear, Silence, Root, Vulnerable, Haste, Taunt).
2. **Penanda Taktikal & Reaksi Elemen (ID 21–25):** Efek status elemental situasional (Soaked, Shock, Petrify, Float, Marked).
3. **Pengubah Stat Universal / Stat Stages (ID 26–37):** Seluruh skill buff dan debuff dari 50 kelas menerapkan pengubah stat seragam (*ATK Up/Down, DEF Up/Down, MAT Up/Down, MDF Up/Down, Speed Up, Crit Focus, Evasion Up, Barrier*). Pemain langsung memahami efeknya secara instan tanpa perlu membaca puluhan nama state berbeda.
4. **Mode Tempur & Stance Spesifik (ID 38–44):** Stance unik untuk kelas spesifik (*Berserk Mode, Dragon Stance, Shadow Mode, Avatar of Guardian, State of Nirvana, Chi Hyper-Burst, Ancestral Protection*).
5. **Pasif Universal (ID 45–47):** State pasif untuk trait aksesoris (*Iron Skin, Mind Focus, Fleet Footed*).
6. **Pasif Alami Ras (ID 48–59):** 12 sifat bawaan ras karakter aktif permanen via `NUSV_RaceSystem`.
7. **Pasif Alami Kelas (ID 60–109):** 50 pasif kelas bawaan terhubung langsung via notetag `<Passive State: ID>` di `Classes.json`.

---

## ☣️ 2. Status Ailments Kanonikal (ID 1 – 20)

| ID | Nama State | Ikon | Prioritas | Pembatasan (*Restriction*) | Durasi | Lepas Kena Hit | Pengaruh Mekanis Formula & Pipeline |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---|
| **#1** | **Death** | `1` | `100` | `Lumpuh Total` | `1 T` | `Tidak` | EXR ×0% |
| **#2** | **Defend** | `81` | `0` | `Bebas` | `1 T` | `Tidak` | Karakteristik Bertahan (Guard) |
| **#3** | **[Reserved]** | `0` | `50` | `Bebas` | `1 T` | `Tidak` | None |
| **#4** | **Poison** | `2` | `60` | `Bebas` | `3 T` | `Tidak` | HRG -5% |
| **#5** | **Burn** | `64` | `60` | `Bebas` | `3 T` | `Tidak` | HRG -4%; ATK -20% |
| **#6** | **Bleed** | `11` | `60` | `Bebas` | `3 T` | `Tidak` | HRG -4% |
| **#7** | **Paralyze** | `9` | `80` | `Bebas` | `3 T` | `Tidak` | AGI -50%; EVA -20% |
| **#8** | **Sleep** | `8` | `90` | `Lumpuh Total` | `2–3 T` | `Ya (100%)` | EVA -100% |
| **#9** | **Confuse** | `6` | `75` | `Serang Acak` | `2–3 T` | `Ya (50%)` | None |
| **#10** | **Curse** | `10` | `55` | `Bebas` | `3 T` | `Tidak` | MRG -100%; TRG -100%; Damage Diterima ×120%; Damage Diterima ×120% |
| **#11** | **Stun** | `22` | `90` | `Lumpuh Total` | `1 T` | `Tidak` | EVA -50% |
| **#12** | **Slow** | `65` | `55` | `Bebas` | `3 T` | `Tidak` | AGI -35%; EVA -15% |
| **#13** | **Freeze** | `65` | `85` | `Lumpuh Total` | `2 T` | `Ya (50%)` | Elemen Fire ×150% |
| **#14** | **Blind** | `3` | `60` | `Bebas` | `3 T` | `Tidak` | HIT -50% |
| **#15** | **Fear** | `82` | `60` | `Bebas` | `2 T` | `Tidak` | DEF -20%; AGI -20% |
| **#16** | **Silence** | `4` | `70` | `Bebas` | `3 T` | `Tidak` | Segel Skill Type #1; Segel Skill Type #2 |
| **#17** | **Root** | `69` | `55` | `Bebas` | `2 T` | `Tidak` | EVA -100%; AGI -50% |
| **#18** | **Vulnerable** | `77` | `50` | `Bebas` | `2 T` | `Tidak` | Damage Diterima ×125%; Damage Diterima ×125% |
| **#19** | **Haste** | `46` | `50` | `Bebas` | `3 T` | `Tidak` | AGI +40% |
| **#20** | **Taunt** | `5` | `70` | `Bebas` | `2 T` | `Tidak` | Target Rate (Agro) ×1000% |

### Rincian Efek Status Ailments
#### 🔹 [#1] Death
- **Ikon & Prioritas Tampilan:** `Icon #1` | Prioritas: `100`
- **Durasi:** `1–1 Giliran` (Turn End)
- **Mekanik:** EXR ×0%
- **Deskripsi Resmi:** *State #1 will be automatically added when HP reaches 0.*

#### 🔹 [#2] Defend
- **Ikon & Prioritas Tampilan:** `Icon #81` | Prioritas: `0`
- **Durasi:** `1–1 Giliran` (Turn End)
- **Mekanik:** Karakteristik Bertahan (Guard)
- **Deskripsi Resmi:** *Aksi bertahan (Guard). Mengurangi damage yang diterima.*

#### 🔹 [#3] [Reserved]
- **Ikon & Prioritas Tampilan:** `Icon #0` | Prioritas: `50`
- **Durasi:** `1–1 Giliran` (Turn End)
- **Mekanik:** None
- **Deskripsi Resmi:** *Slot cadangan sistem.*

#### 🔹 [#4] Poison
- **Ikon & Prioritas Tampilan:** `Icon #2` | Prioritas: `60`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** HRG -5%
- **Deskripsi Resmi:** *<HRG Plus: -5%> Racun murni: Mengurangi 5% Max HP setiap turn selama 3 turn.*

#### 🔹 [#5] Burn
- **Ikon & Prioritas Tampilan:** `Icon #64` | Prioritas: `60`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** HRG -4%; ATK -20%
- **Deskripsi Resmi:** *<HRG Plus: -4%> Luka bakar api: Mengurangi 4% Max HP setiap turn dan ATK fisik -20% selama 3 turn.*

#### 🔹 [#6] Bleed
- **Ikon & Prioritas Tampilan:** `Icon #11` | Prioritas: `60`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** HRG -4%
- **Deskripsi Resmi:** *<HRG Plus: -4%> Pendarahan akibat luka sabetan: Mengurangi 4% Max HP setiap turn selama 3 turn.*

#### 🔹 [#7] Paralyze
- **Ikon & Prioritas Tampilan:** `Icon #9` | Prioritas: `80`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** AGI -50%; EVA -20%
- **Deskripsi Resmi:** *<Custom Action Start Effect> if (Math.random() < 0.25) {   user.clearActions();   var msg = user.name() + ' lumpuh dan tidak dapat bergerak!';   $gameMessage.add(msg); } </Custom Action Start Effect> Kelumpuhan otot & saraf: Kecepatan (AGI) -50%, Evasion -20%, dan chance 25% gagal bertindak per aksi.*

#### 🔹 [#8] Sleep
- **Ikon & Prioritas Tampilan:** `Icon #8` | Prioritas: `90`
- **Durasi:** `2–3 Giliran` (Turn End)
- **Mekanik:** EVA -100%
- **Deskripsi Resmi:** *Tertidur pulas: Tidak dapat bertindak dan Evasion 0. Bangun seketika saat menerima kerusakan.*

#### 🔹 [#9] Confuse
- **Ikon & Prioritas Tampilan:** `Icon #6` | Prioritas: `75`
- **Durasi:** `2–3 Giliran` (Turn End)
- **Mekanik:** None
- **Deskripsi Resmi:** *Kebingungan pikiran: Menyerang kawan atau lawan secara acak selama 2-3 turn. Chance 50% pulih saat kena pukul.*

#### 🔹 [#10] Curse
- **Ikon & Prioritas Tampilan:** `Icon #10` | Prioritas: `55`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** MRG -100%; TRG -100%; Damage Diterima ×120%; Damage Diterima ×120%
- **Deskripsi Resmi:** *Kutukan jurang: Menyegel regenerasi MP & SP dan meningkatkan kerusakan yang diterima sebesar 20% selama 3 turn.*

#### 🔹 [#11] Stun
- **Ikon & Prioritas Tampilan:** `Icon #22` | Prioritas: `90`
- **Durasi:** `1–1 Giliran` (Turn End)
- **Mekanik:** EVA -50%
- **Deskripsi Resmi:** *Tersentak / Pusing (Stun): Kehilangan giliran bertindak selama tepat 1 turn.*

#### 🔹 [#12] Slow
- **Ikon & Prioritas Tampilan:** `Icon #65` | Prioritas: `55`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** AGI -35%; EVA -15%
- **Deskripsi Resmi:** *Perlambatan gerak (Slow): Kecepatan (AGI) -35% dan Evasion -15% selama 3 turn.*

#### 🔹 [#13] Freeze
- **Ikon & Prioritas Tampilan:** `Icon #65` | Prioritas: `85`
- **Durasi:** `2–2 Giliran` (Turn End)
- **Mekanik:** Elemen Fire ×150%
- **Deskripsi Resmi:** *Membeku es (Freeze): Lumpuh total tidak dapat bertindak, rentan terhadap serangan Api (+50% Fire Damage). Cair saat kena pukul 50%.*

#### 🔹 [#14] Blind
- **Ikon & Prioritas Tampilan:** `Icon #3` | Prioritas: `60`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** HIT -50%
- **Deskripsi Resmi:** *<HIT Plus: -50%> Kebutaan mata (Blind): Mengurangi Akurasi Serangan (HIT) sebesar 50% selama 3 turn.*

#### 🔹 [#15] Fear
- **Ikon & Prioritas Tampilan:** `Icon #82` | Prioritas: `60`
- **Durasi:** `2–2 Giliran` (Turn End)
- **Mekanik:** DEF -20%; AGI -20%
- **Deskripsi Resmi:** *Ketakutan mental (Fear): Mengurangi DEF -20% dan AGI -20% selama 2 turn.*

#### 🔹 [#16] Silence
- **Ikon & Prioritas Tampilan:** `Icon #4` | Prioritas: `70`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** Segel Skill Type #1; Segel Skill Type #2
- **Deskripsi Resmi:** *Pembungkaman mantra (Silence): Menyegel pelafalan sihir (Magic Skills) selama 3 turn.*

#### 🔹 [#17] Root
- **Ikon & Prioritas Tampilan:** `Icon #69` | Prioritas: `55`
- **Durasi:** `2–2 Giliran` (Turn End)
- **Mekanik:** EVA -100%; AGI -50%
- **Deskripsi Resmi:** *Jeratan akar/tanah (Root): Tidak dapat menghindar (EVA 0%) dan Kecepatan (AGI) -50% selama 2 turn.*

#### 🔹 [#18] Vulnerable
- **Ikon & Prioritas Tampilan:** `Icon #77` | Prioritas: `50`
- **Durasi:** `2–2 Giliran` (Turn End)
- **Mekanik:** Damage Diterima ×125%; Damage Diterima ×125%
- **Deskripsi Resmi:** *Kerentanan zirah (Vulnerable): Menerima bonus kerusakan fisik dan sihir +25% selama 2 turn.*

#### 🔹 [#19] Haste
- **Ikon & Prioritas Tampilan:** `Icon #46` | Prioritas: `50`
- **Durasi:** `3–3 Giliran` (Turn End)
- **Mekanik:** AGI +40%
- **Deskripsi Resmi:** *Percepatan waktu (Haste): Meningkatkan Kecepatan Aksi (AGI) sebesar +40% selama 3 turn.*

#### 🔹 [#20] Taunt
- **Ikon & Prioritas Tampilan:** `Icon #5` | Prioritas: `70`
- **Durasi:** `2–2 Giliran` (Turn End)
- **Mekanik:** Target Rate (Agro) ×1000%
- **Deskripsi Resmi:** *Provokasi tempur (Taunt): Memusatkan serangan seluruh musuh kepada pengguna (TGR 1000%) selama 2 turn.*

---

## ⚡ 3. Penanda Taktikal & Kondisi Elemen (ID 21 – 25)

| ID | Nama State | Ikon | Prioritas | Pembatasan | Durasi | Efek Sinergi Taktikal & Mekanik |
|:---:|:---|:---:|:---:|:---:|:---|
| **#21** | **Soaked** | `68` | `50` | `Bebas` | `3 T` | Elemen Fire ×50%; Elemen Earth ×150% |
| **#22** | **Shock** | `66` | `55` | `Bebas` | `2 T` | AGI -20%; Damage Diterima ×120% |
| **#23** | **Petrify** | `81` | `95` | `Lumpuh Total` | `2 T` | DEF +100%; MDF +100% |
| **#24** | **Float** | `82` | `50` | `Bebas` | `3 T` | Elemen Thunder ×0% |
| **#25** | **Marked** | `77` | `50` | `Bebas` | `3 T` | EVA -20%; CEV -20% |

### Rincian Sinergi Taktikal
#### 🔸 [#21] Soaked
- **Deskripsi:** *Kondisi basah kuyup: Damage Api -50%, namun menerima +50% Damage Petir selama 3 turn.*

#### 🔸 [#22] Shock
- **Deskripsi:** *Kondisi tersetrum: Kecepatan -20% dan menerima kerusakan fisik +20% selama 2 turn.*

#### 🔸 [#23] Petrify
- **Deskripsi:** *Membatu total (Petrify): Lumpuh total tidak dapat beraksi, namun DEF & MDF berlipat 200% selama 2 turn.*

#### 🔸 [#24] Float
- **Deskripsi:** *Melayang (Float): Kebal terhadap seluruh serangan berelemen Tanah (Earth / Quake) selama 3 turn.*

#### 🔸 [#25] Marked
- **Deskripsi:** *Ditandai (Marked): Evasion -20% dan peluang terkena serangan Critical musuh meningkat +20% selama 3 turn.*

---

## 📊 4. Pengubah Stat Universal / Stat Stages (ID 26 – 37)

Sistem ini bekerja seperti kenaikan/penurunan *Stage* pada Pokémon. Seluruh jurus penguat dan pelemah dari 50 kelas menerapkan salah satu dari ID berikut:

| ID | Nama Modifikasi Stat | Ikon | Durasi | Nilai Modifikasi (*Stage*) | Keterangan & Skill Pengguna Contoh |
|:---:|:---|:---:|:---:|:---:|:---|
| **#26** | **ATK Up** | `76` | `3 Turn` | **Serangan Fisik (ATK) +25%** | Battle Cry (Fighter), War Howl (Warrior), King's Dominion (Champion) |
| **#27** | **ATK Down** | `76` | `3 Turn` | **Serangan Fisik (ATK) -25%** | Dread Provocation (Death Knight), Suppressing Strike |
| **#28** | **DEF Up** | `81` | `3 Turn` | **Pertahanan Fisik (DEF) +30%** | War Howl, Granite Wall, Frost Armor, Knight's Challenge |
| **#29** | **DEF Down** | `81` | `3 Turn` | **Pertahanan Fisik (DEF) -30%** | Sunder Armor, Bone Crusher, Colossus Shatter |
| **#30** | **MAT Up** | `64` | `3 Turn` | **Serangan Sihir (MAT) +25%** | Inner Focus, Arcane Charge |
| **#31** | **MAT Down** | `64` | `3 Turn` | **Serangan Sihir (MAT) -25%** | Magic Dampener, Mana Disrupt |
| **#32** | **MDF Up** | `72` | `3 Turn` | **Pertahanan Sihir (MDF) +30%** | Granite Wall (Geomancer), Sacred Ward (Cleric) |
| **#33** | **MDF Down** | `72` | `3 Turn` | **Pertahanan Sihir (MDF) -30%** | Spirit Cleave, Hex of Frailty |
| **#34** | **Speed Up** | `82` | `3 Turn` | **Kecepatan Aksi (AGI) +35%** | Tailwind Aura (Windrunner), Grand Haste (Chronon), Gale Step |
| **#35** | **Critical Focus** | `76` | `3 Turn` | **Peluang Kritikal (CRI) +30%** | Eagle Eye (Archer), Hawkeye Precision, Focus Energy |
| **#36** | **Evasion Up** | `82` | `3 Turn` | **Peluang Elakan (EVA) +25%** | Tailwind Aura, Magnetic Repulsion, Shadow Clone Trick |
| **#37** | **Barrier** | `72` | `3 Turn` | **Damage Diterima (PDR & MDR) -30%** | Dragon Scale Guard, Aether Barrier, Intercept |

---

## 🥋 5. Mode Tempur & Kuda-kuda Khusus (ID 38 – 44)

| ID | Nama Mode Tempur | Ikon | Durasi | Kelas Terkait | Efek & Mekanik Khusus |
|:---:|:---|:---:|:---:|:---:|:---|
| **#38** | **Berserk Mode** | `76` | `3 Turn` | **Berserker (#30 Berserker Frenzy)** | ATK +50%, DEF -25%, menguras 5% HP per turn |
| **#39** | **Dragon Stance** | `76` | `3 Turn` | **Dragoon (#72 Dragon Stance)** | ATK +25%, AGI +20%, Counter Rate +30% |
| **#40** | **Shadow Mode** | `82` | `2 Turn` | **Thief / Shadow Walker (#221 Shadow Meld)** | Tidak dapat ditarget (TGR 5%), Evasion +60%, Serangan berikutnya pasti Critical |
| **#41** | **Avatar of Guardian** | `81` | `3 Turn` | **Paladin / Guardian (#347 Avatar of Guardian)** | Mengunci target (Taunt 1000%), DEF +50%, MDF +50%, Efisiensi Bertahan +50% |
| **#42** | **State of Nirvana** | `72` | `3 Turn` | **Monk / Asura (#81 State of Nirvana)** | Kebal total 100% terhadap seluruh debuff & ailments, SP Regen +10%, MDF +30% |
| **#43** | **Chi Hyper-Burst** | `76` | `2 Turn` | **Qi Master (#76 Chi Hyper-Burst)** | Imun penurunan debuff stat, ATK & MAT +25%, SP Regen +8% |
| **#44** | **Ancestral Protection** | `72` | `3 Turn` | **Shaman (#163 Ancestral Spirit Ward)** | Mengurangi damage 20% dan menolak 1 serangan fatal (Endure 1 HP) |

---

## 🛡️ 6. Pasif Universal Peralatan (ID 45 – 47)

| ID | Nama Pasif | Ikon | Tipe | Efek Modifikasi Permanen |
|:---:|:---|:---:|:---:|:---|
| **#45** | **Pasif: Iron Skin** | `81` | Auto-Passive | Meningkatkan Pertahanan Fisik (**DEF +10%**) permanen |
| **#46** | **Pasif: Mind Focus** | `64` | Auto-Passive | Meningkatkan Serangan Sihir (**MAT +10%**) dan Max MP +10% permanen |
| **#47** | **Pasif: Fleet Footed** | `82` | Auto-Passive | Meningkatkan Kecepatan (**AGI +15%**) dan Elakan (**EVA +5%**) permanen |

---

## 🧬 7. 12 Pasif Alami Ras Karakter (ID 48 – 59)

Pasif alami ras terpasang otomatis ke aktor berdasarkan penentuan ras bawaan di `NUSV_RaceSystem`:

| State ID | Nama Ras | Nama Internasional | Ikon | Modifikator Atribut Dasar (6 Base Stats) | Lore & Karakteristik |
|:---:|:---|:---:|:---:|:---|:---|
| **#48** | **Ras: Pribumi** | *Human* | `86` | STR ×1.0, INT ×1.0, DEX ×1.0, AGI ×1.0, VIT ×1.0, LUK ×1.0 | Ras manusia fana yang membentuk tulang punggung peradaban daratan utama. Sangat adaptif dan fleksibel dalam penentuan takdir. |
| **#49** | **Ras: Wahanarsa** | *Noble Human* | `87` | STR ×0.9, INT ×1.1, DEX ×1.1, AGI ×1.0, VIT ×0.9, LUK ×1.0 | Bangsawan terdidik Mandala, penguasa birokrasi dan akademi Loka Cakra. Menguasai teori sihir dan taktik, namun fisik dimanjakan kemewahan. |
| **#50** | **Ras: Asrivana** | *Elf* | `73` | STR ×0.9, INT ×1.1, DEX ×1.0, AGI ×1.1, VIT ×0.9, LUK ×1.0 | Ras Elf pelindung Hutan Suci Astradipa. Memiliki afinitas luar biasa terhadap sihir alam dan kelincahan akrobatik di dahan pohon raksasa. |
| **#51** | **Ras: Avesari** | *Demigod* | `74` | STR ×1.0, INT ×1.1, DEX ×1.0, AGI ×0.9, VIT ×1.1, LUK ×0.9 | Keturunan cahaya suci Sang Hyang di Avalerion. Membawa pendaran energi suci dan ketahanan spiritual tinggi dengan gaya tempur kokoh ortodoks. |
| **#52** | **Ras: Butoraksa** | *Orc* | `105` | STR ×1.1, INT ×0.9, DEX ×0.9, AGI ×1.0, VIT ×1.1, LUK ×1.0 | Raksasa berkulit hijau/merah dari Gua Garbhagiri. Tenaga otot luar biasa dan haus kehormatan perang, namun menolak ilmu akademis rumit. |
| **#53** | **Ras: Garuda** | *Avian* | `69` | STR ×0.9, INT ×1.0, DEX ×1.1, AGI ×1.1, VIT ×0.9, LUK ×1.0 | Manusia burung bersayap emas dari Nusa Sayendra. Penguasa langit dengan inisiatif kecepatan dan akurasi tukikan mematikan. |
| **#54** | **Ras: Hanorok** | *Monkey Beastman* | `104` | STR ×0.9, INT ×1.0, DEX ×1.1, AGI ×1.1, VIT ×0.9, LUK ×1.0 | Kaum Beastmen kera berakal budi tinggi dari Astradipa. Diberkati kelicikan Monkey King, master penyergapan, taktik perangkap, dan kombo kilat. |
| **#55** | **Ras: Nagarasven** | *Dragonkin* | `123` | STR ×1.1, INT ×1.1, DEX ×1.0, AGI ×0.9, VIT ×1.0, LUK ×0.9 | Reptil purba raksasa berakal budi tinggi dari lereng vulkanik Agnitra. Bersisik karang keras dengan nafas api destruktif penjaga pusaka kuno. |
| **#56** | **Ras: Rakshorien** | *Dark Elf* | `71` | STR ×0.9, INT ×1.1, DEX ×1.0, AGI ×1.0, VIT ×0.9, LUK ×1.1 | Elf buangan di bawah tanah Gua Wisamaya. Menguasai sihir bayangan, cakar beracun, dan kutukan berdarah dengan mata merah menyala. |
| **#57** | **Ras: Troliogoro** | *Troll* | `134` | STR ×1.0, INT ×1.0, DEX ×1.1, AGI ×0.9, VIT ×1.1, LUK ×0.9 | Pandai besi raksasa dari dataran tinggi Agnigarba. Kulitnya menyatu dengan logam cair sekeras baja dengan keahlian tempa dewa, namun serakah emas. |
| **#58** | **Ras: Dewantara** | *Demigod Knight* | `128` | STR ×1.1, INT ×1.1, DEX ×0.9, AGI ×1.0, VIT ×1.0, LUK ×0.9 | Ksatria suci surgawi penunggang Griffin di Avalerion. Pengawal hukum dunia dengan kedisiplinan militer dan pendaran cahaya suci. |
| **#59** | **Ras: Bhuta** | *Demonkin* | `135` | STR ×1.1, INT ×1.0, DEX ×0.9, AGI ×1.0, VIT ×0.9, LUK ×1.1 | Iblis elit komandan perang di Raksamala. Antitesis Avesari dengan kekuatan teror brutal dan manipulasi energi kegelapan pekat Sangrahal. |

---

## ⚔️ 8. 50 Pasif Alami Kelas (ID 60 – 109)

Setiap kelas memiliki 1 pasif alami eksklusif yang disematkan langsung via notetag `<Passive State: ID>` di `Classes.json`:

| State ID | Nama Pasif Kelas | Ikon | Target Kelas & Tier | Efek Modifikasi Parameter & Traits |
|:---:|:---|:---:|:---|:---|
| **#60** | **Pasif: Battle Spirit** | `96` | **Fighter** | ATK +8% |
| **#61** | **Pasif: Heavy Impact** | `99` | **Warrior** | ATK +12% |
| **#62** | **Pasif: Vanguard Aegis** | `128` | **Squire** | DEF +15%; GRD ×120% |
| **#63** | **Pasif: Rhythm Striker** | `104` | **Brawler** | AGI +15% |
| **#64** | **Pasif: Veteran Resolve** | `96` | **Mercenary** | ATK +15% |
| **#65** | **Pasif: Fortress Bastion** | `128` | **Knight** | DEF +20%; MDF +20%; GRD ×125% |
| **#66** | **Pasif: Flowing Stance** | `104` | **Martial Artist** | AGI +20% |
| **#67** | **Pasif: Unyielding Dominance** | `97` | **Champion** | ATK +20% |
| **#68** | **Pasif: Dragonfang Skystrike** | `101` | **Dragoon** | ATK +20% |
| **#69** | **Pasif: Aegis of Sanctuary** | `128` | **Paladin** | DEF +25%; MDF +25% |
| **#70** | **Pasif: Asura Meridian** | `104` | **Monk** | ATK +25%; CRI +15% |
| **#71** | **Pasif: Bloodrage Immortality** | `97` | **Berserker** | ATK +25% |
| **#72** | **Pasif: Abyssal Despair** | `98` | **Death Knight** | DEF +30%; MDF +30% |
| **#73** | **Pasif: Aegis of Radiance** | `128` | **Holy Knight** | DEF +25%; MDF +25%; Damage Diterima ×85% |
| **#74** | **Pasif: Meridian Annihilation** | `104` | **Brahma** | AGI +35% |
| **#75** | **Pasif: Celestial Skystrike** | `101` | **Sky Sovereign** | ATK +30% |
| **#76** | **Pasif: Mana Attunement** | `112` | **Apprentice** | MAT +8%; PHA ×90% |
| **#77** | **Pasif: Elemental Overload** | `112` | **Magician** | MAT +15% |
| **#78** | **Pasif: Divine Grace** | `113` | **Acolyte** | REC ×120%; MRG +2% |
| **#79** | **Pasif: Nether Siphon** | `114` | **Occultist** | MAT +15% |
| **#80** | **Pasif: Arcane Amplification** | `112` | **Mage** | MAT +20% |
| **#81** | **Pasif: Sanctified Aura** | `113` | **Cleric** | REC ×125%; HRG +3% |
| **#82** | **Pasif: Soul Harvester** | `114` | **Cultist** | MAT +20% |
| **#83** | **Pasif: Blazing Conflagration** | `64` | **Elementalist - Pyromancer** | MAT +20% |
| **#84** | **Pasif: Tidal Resonance** | `66` | **Elementalist - Hydromancer** | MAT +15%; MDF +15% |
| **#85** | **Pasif: Tectonic Bulwark** | `67` | **Elementalist - Geomancer** | DEF +20%; MAT +15% |
| **#86** | **Pasif: Tempest Grace** | `68` | **Elementalist - Aeromancer** | AGI +25%; EVA +15% |
| **#87** | **Pasif: High-Voltage Surge** | `69` | **Elementalist - Electromancer** | MAT +20%; AGI +15% |
| **#88** | **Pasif: Glacial Subzero** | `65` | **Elementalist - Cryomancer** | MAT +20% |
| **#89** | **Pasif: Magnetic Polarization** | `70` | **Elementalist - Ferromancer** | DEF +20%; MAT +20% |
| **#90** | **Pasif: Resonance Fracture** | `71` | **Elementalist - Echomancer** | MAT +20%; HIT +15% |
| **#91** | **Pasif: Grace of Rebirth** | `113` | **Priest** | REC ×130%; HRG +3% |
| **#92** | **Pasif: Grave Mastery** | `114` | **Necromancer** | MMP +15%; MAT +20% |
| **#93** | **Pasif: Archon Dual-Cast** | `112` | **Archmage** | MAT +35% |
| **#94** | **Pasif: Supreme Miracle** | `113` | **High Priest** | REC ×150% |
| **#95** | **Pasif: Calamity Singularity** | `114` | **Warlock** | MAT +30% |
| **#96** | **Pasif: Ancestral Dominion** | `115` | **Shaman** | HRG +5%; MRG +5%; TRG +5% |
| **#97** | **Pasif: Primordial Dragon Awakening** | `101` | **Dragon Aspect** | ATK +25%; MAT +35% |
| **#98** | **Pasif: Swift Ambush** | `117` | **Scout** | HIT +5%; EVA +5% |
| **#99** | **Pasif: Eagle Eye** | `118` | **Archer** | HIT +10% |
| **#100** | **Pasif: Shadow Celerity** | `119` | **Thief** | CRI +8%; AGI +10% |
| **#101** | **Pasif: Predator Instinct** | `118` | **Ranger** | HIT +15% |
| **#102** | **Pasif: Lethal Ambush** | `119` | **Rogue** | EVA +10%; CRI +12% |
| **#103** | **Pasif: Deadly Piercing** | `118` | **Sniper** | HIT +25% |
| **#104** | **Pasif: Viper Assassination** | `120` | **Assassin** | CRI +20% |
| **#105** | **Pasif: Behemoth Packbond** | `121` | **Beastmaster** | ATK +20%; DEF +20%; AGI +20% |
| **#106** | **Pasif: Eclipse Phantom** | `122` | **Shadow Walker** | EVA +25%; CRI +25% |
| **#107** | **Pasif: Sonic Tempest** | `123` | **Windrunner** | AGI +50% |
| **#108** | **Pasif: Temporal Overwrite** | `124` | **Chronomancer** | AGI +30% |
| **#109** | **Pasif: Entropy Collapse** | `125` | **Void Incarnate** | ATK +35%; MAT +35% |