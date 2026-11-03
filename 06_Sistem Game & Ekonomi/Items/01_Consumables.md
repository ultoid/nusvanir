---
title: Database_Consumables
tags:
  - Sistem_Game_Ekonomi
  - Items
  - Consumables
  - Turn_Based_RPG
---

# 🧪 Database Item: Consumables (Barang Konsumsi & Obat Tempur)

Dokumen ini mencakup seluruh **Item Konsumsi (Consumables)** resmi dalam dunia Nusvanir yang dapat digunakan oleh karakter selama pertempuran (*Turn-Based Combat*) maupun saat penjelajahan lapangan (*Menu/Field*).

> [!NOTE]
> **Aturan Mekanik Pertempuran Turn-Based Nusvanir:**
> - Menggunakan item dalam pertempuran mengonsumsi **1 Tindakan Giliran (Action Turn)** karakter.
> - **Sistem 3 Sumber Daya:** HP (Darah), MP (Sihir), dan SP (Stamina) dipulihkan menggunakan kategori ramuan yang spesifik.
> - **Rasio Jual:** Seluruh item konsumsi dapat dijual kembali ke toko dengan harga **40% (0.4x)** dari harga beli pasar.

---

## 1. Ramuan Pemulih HP (Health Recovery — 3 Tier)

| ID | Nama Item | Tier | Target | Efek Mekanik Tempur | Harga Beli | Harga Jual (40%) | Deskripsi In-Game |
| :---: | :---| :---: | :---: | :---| :---: | :---: | :---|
| **#01** | **Potion** | T1 | 1 Sekutu | Pulihkan **200 HP** flat (~25%) | 50 Tamra | 20 Tamra | Ramuan obat dasar penutup luka dan pemulih sedikit darah. |
| **#02** | **Hi-Potion** | T2 | 1 Sekutu | Pulihkan **800 HP** flat (~50%) | 250 Tamra | 1 Rajata | Ramuan pekat berkhasiat tinggi pemulih separuh darah. |
| **#03** | **Max Potion** | T3 | 1 Sekutu | Pulihkan **100% HP** | 1 Kencana | 40 Rajata | Eliksir darah murni yang menyembuhkan total seluruh luka fisik. |

---

## 2. Ramuan Pemulih MP (Mana Recovery — 3 Tier)

| ID | Nama Item | Tier | Target | Efek Mekanik Tempur | Harga Beli | Harga Jual (40%) | Deskripsi In-Game |
| :---: | :---| :---: | :---: | :---| :---: | :---: | :---|
| **#04** | **Ether** | T1 | 1 Sekutu | Pulihkan **50 MP** flat (~25%) | 80 Tamra | 32 Tamra | Cairan bening penyegar aliran mana dan fokus mantra dasar. |
| **#05** | **Hi-Ether** | T2 | 1 Sekutu | Pulihkan **150 MP** flat (~50%) | 400 Tamra | 1R 60T | Ekstrak kristal mana pekat pemulih cadangan energi sihir. |
| **#06** | **Max Ether** | T3 | 1 Sekutu | Pulihkan **100% MP** | 1K 50R | 60 Rajata | Mata air aether mistis yang memulihkan total energi sihir. |

---

## 3. Ramuan Pemulih SP (Stamina Points — 3 Tier)

| ID | Nama Item | Tier | Target | Efek Mekanik Tempur | Harga Beli | Harga Jual (40%) | Deskripsi In-Game |
| :---: | :---| :---: | :---: | :---| :---: | :---: | :---|
| **#07** | **Stamina Drop** | T1 | 1 Sekutu | Pulihkan **25 SP** | 60 Tamra | 24 Tamra | Tetesan tonik penyegar napas pemulih stamina fisik dasar. |
| **#08** | **Hi-Stamina** | T2 | 1 Sekutu | Pulihkan **60 SP** | 300 Tamra | 1R 20T | Ramuan ginseng gunung pengembali stamina jurus tempur. |
| **#09** | **Max Stamina** | T3 | 1 Sekutu | Pulihkan **100% SP** | 1K 20R | 48 Rajata | Tonik purba pembakar stamina hingga kapasitas maksimal. |

---

## 4. Elixir Gabungan (All-in-One — 2 Tier) & Resureksi (Revival)

| ID | Nama Item | Tier | Target | Efek Mekanik Tempur | Harga Beli | Harga Jual (40%) | Deskripsi In-Game |
| :---: | :---| :---: | :---: | :---| :---: | :---: | :---|
| **#10** | **Elixir** | T1 | 1 Sekutu | Pulihkan **50% HP, MP, dan SP** | 3 Kencana | 1K 20R | Ramuan gabungan yang menyegarkan separuh darah, mana, dan stamina. |
| **#11** | **Max Elixir** | T2 | 1 Sekutu | Pulihkan **100% HP, MP, dan SP** | 8 Kencana | 3K 20R | Mukjizat surgawi yang memulihkan penuh seluruh HP, MP, dan SP. |
| **#12** | **Phoenix Feather** | T1 | 1 Sekutu Gugur | Bangkitkan dengan **30% HP** | 500 Tamra | 2 Rajata | Bulu unggas api pemanggil sukma petualang yang gugur. |
| **#13** | **Sacred Tear** | T2 | 1 Sekutu Gugur | Bangkitkan dengan **100% HP & SP** | 4 Kencana | 1K 60R | Air mata suci yang membangkitkan sekutu dengan kekuatan penuh. |

---

## 5. Penawar Status Negatif (Diselaraskan ke State Kanonikal)

| ID | Nama Item | Target | Status yang Disembuhkan | Harga Beli | Harga Jual (40%) | Deskripsi In-Game |
| :---: | :---| :---: | :---| :---: | :---: | :---|
| **#14** | **Antidote** | 1 Sekutu | Racun *Poison* (#4) & Basah *Soaked* (#21) | 40 Tamra | 16 Tamra | Penawar herbal penetral bisa racun dalam aliran darah. |
| **#15** | **Burn Salve** | 1 Sekutu | Luka bakar *Burn* (#5) | 50 Tamra | 20 Tamra | Salep dingin pereda perih luka bakar kobaran api. |
| **#16** | **Bandage** | 1 Sekutu | Pendarahan *Bleed* (#6) | 40 Tamra | 16 Tamra | Perban kain steril penghenti pendarahan luka tebas. |
| **#17** | **Paralyze Heal** | 1 Sekutu | Kebas *Paralyze* (#7), Jeratan *Root* (#17), & *Shock* (#22) | 60 Tamra | 24 Tamra | Ramuan pelemas otot kaku akibat kelumpuhan dan jeratan. |
| **#18** | **Smelling Salts** | 1 Sekutu | Tidur *Sleep* (#8) & Bingung *Confuse* (#9) | 60 Tamra | 24 Tamra | Garam aroma tajam penyadar pikiran linglung dan kantuk. |
| **#19** | **Warm Brew** | 1 Sekutu | Beku *Freeze* (#13) & Lambat *Slow* (#12) | 60 Tamra | 24 Tamra | Seduhan rempah penghangat tubuh kaku akibat hawa beku. |
| **#20** | **Eye Drops** | 1 Sekutu | Kebutaan *Blind* (#14) | 40 Tamra | 16 Tamra | Tetes mata pembersih penglihatan dari debu dan kegelapan. |
| **#21** | **Echo Herb** | 1 Sekutu | Bisu *Silence* (#16) | 50 Tamra | 20 Tamra | Daun aromatik pelega pita suara penyalur pelafalan mantra. |
| **#22** | **Holy Water** | 1 Sekutu | Kutukan *Curse* (#10) & Takut *Fear* (#15) | 100 Tamra | 40 Tamra | Air suci berkah cahaya pengusir kutukan dan jeratan takut. |
| **#23** | **Panacea** | 1 Sekutu | **Seluruh Status Ailment** (#4 s/d #17, #21, #22, #23) | 500 Tamra | 2 Rajata | Ramuan mukjizat pembersih segala jenis penyakit dan kutukan. |

---

## 6. Tonik Buff Tempur & Utilitas Taktis

| ID | Nama Item | Target | Efek Mekanik Tempur (Durasi 4 Turn) | Harga Beli | Harga Jual (40%) | Deskripsi In-Game |
| :---: | :---| :---: | :---| :---: | :---: | :---|
| **#24** | **Might Tonic** | 1 Sekutu | Memberi buff *ATK Up* (+25% ATK) | 150 Tamra | 60 Tamra | Tonik penstimulasi kekuatan otot pemukul senjata. |
| **#25** | **Iron Tonic** | 1 Sekutu | Memberi buff *DEF Up* (+30% DEF) | 150 Tamra | 60 Tamra | Tonik pengeras daya tahan kulit menahan benturan. |
| **#26** | **Mystic Tonic** | 1 Sekutu | Memberi buff *MAT Up* (+25% MAT) | 150 Tamra | 60 Tamra | Tonik penajam fokus akal pelipatganda daya sihir. |
| **#27** | **Ward Tonic** | 1 Sekutu | Memberi buff *MDF Up* (+30% MDF) | 150 Tamra | 60 Tamra | Tonik pelindung aura tubuh penangkal gelombang mantra. |
| **#28** | **Swift Tonic** | 1 Sekutu | Memberi buff *Speed Up* (+35% Action Speed) | 180 Tamra | 72 Tamra | Tonik pelincah derap langkah pemacu inisiatif giliran. |
| **#29** | **Smoke Bomb** | Seluruh Tim | Kabur 100% dari pertarungan biasa (*Non-Boss*) | 100 Tamra | 40 Tamra | Bom asap pekat pembuat tirai pelarian taktis seketika. |
