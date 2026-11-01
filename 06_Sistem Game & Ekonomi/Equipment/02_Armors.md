---
title: Armors_Database
tags:
  - Sistem_Game_Ekonomi
  - Equipment
  - Armor_Database
  - Turn_Based_RPG
---

# 🛡️ Database Perlengkapan: Armors & Protective Gear (Zirah, Tameng, Aksesori, & Relik)

Dokumen ini memuat seluruh **130 Zirah & Pelindung Resmi** di dunia Nusvanir yang telah terkalibrasi ke dalam sistem **Turn-Based RPG**, mengacu pada [nusvanir-combat-stats/SKILL.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/.agents/skills/nusvanir-combat-stats/SKILL.md).

> [!NOTE]
> **Struktur Pelindung Nusvanir:**
> - **Slot Perlengkapan (etypeId):** Secondary Weapon (Tameng/Offhand), Helm, Armor (Body), Boots, Accessory, Relic.
> - **Kategori Armor:** Heavy Armor, Light Armor, Magic Robe, Heavy Shield, Light Shield, Accessories, & Relics.
> - **Sistem Set Bonus Regional:** Memasang set zirah faksi membuka sinergi pasif kuat yang selaras dengan kultur dan biologi ras bersangkutan.
> - **Slot Aksesori & Relik Universal:** Seluruh kelas dapat mengenakan Aksesori dan Relik tanpa batasan kelas zirah.

---

# BAGIAN I: PERLENGKAPAN PELINDUNG DASAR (BASE ARMORS — TIER 1 S/D TIER 5)

## 🛡️ Heavy Armor (Pelindung Badan Berat)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **01** | **Iron Plate** | `DEF +14` | `<VIT: +2>`, `<STR: +1>`, `<Max SP: +10>`, `<Action Speed: -1>` | Action Speed -1 | Baju zirah pelat besi berat pelindung dada garis depan. |
| **T2** | **02** | **Steel Plate** | `DEF +24` | `<VIT: +4>`, `<STR: +2>`, `<Max SP: +20>`, `<Action Speed: -2>` | Action Speed -2 | Zirah baja tempaan utuh penahan benturan senjata tajam. |
| **T3** | **03** | **Silver Plate** | `DEF +38` | `<VIT: +7>`, `<STR: +3>`, `<Max SP: +30>`, `<Action Speed: -2>` | Action Speed -2; Dark Resistance +15% | Baju zirah lempeng perak pelindung dari sihir kegelapan. |
| **T4** | **04** | **Mithril Plate** | `DEF +58` | `<VIT: +11>`, `<STR: +5>`, `<Max SP: +45>` | Tanpa penalti Action Speed | Baju zirah mithril yang sangat tangguh namun ringan dipakai. |
| **T5** | **05** | **Adamantite Warplate** | `DEF +84` | `<VIT: +16>`, `<STR: +7>`, `<Max SP: +60>`, `<Physical Damage Reduction: +8%>` | Physical Damage Reduction +8% | Zirah perang adamantite benteng berjalan tak tertembus. |


## 🛡️ Light Armor (Pelindung Badan Ringan)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **06** | **Leather Vest** | `DEF +9` | `<AGI: +1>`, `<DEX: +1>`, `<Evasion: +2%>` | Evasion +2% | Rompi kulit binatang samakan sederhana penjaga kelincahan. |
| **T2** | **07** | **Hard Leather Vest** | `DEF +16` | `<AGI: +3>`, `<DEX: +2>`, `<Evasion: +3%>` | Evasion +3% | Baju kulit tebal berlapis paku keling untuk perlindungan ekstra. |
| **T3** | **08** | **Beast Hidecoat** | `DEF +26, MDF +5` | `<AGI: +5>`, `<DEX: +3>`, `<MDF: +5>`, `<Evasion: +5%>` | Evasion +5%; Frost Resistance +10% | Mantel kulit monster liar yang tahan tebasan dan cuaca dingin. |
| **T4** | **09** | **Drake Scale Vest** | `DEF +40, MDF +10` | `<AGI: +8>`, `<DEX: +5>`, `<MDF: +10>`, `<Evasion: +7%>` | Evasion +7%; Fire Resistance +15% | Rompi sisik naga muda berdaya lentur dan tahan unsur elemen. |
| **T5** | **10** | **Dragon Carapace** | `DEF +60, MDF +18` | `<AGI: +12>`, `<DEX: +7>`, `<MDF: +18>`, `<Evasion: +10%>`, `<Action Speed: +4>` | Evasion +10%; Action Speed +4 | Baju pelindung karapas naga purba yang sangat ringan dan ulet. |


## 🛡️ Magic Robe (Jubah Tenun Sihir)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **11** | **Cotton Robe** | `DEF +5, MDF +12` | `<INT: +2>`, `<Max MP: +15>`, `<MRG Plus: +0.5%>` | MP Regen +0.5% | Jubah katun halus penenang pikiran murid sekolah sihir. |
| **T2** | **12** | **Wool Robe** | `DEF +9, MDF +22` | `<INT: +4>`, `<Max MP: +30>`, `<MRG Plus: +1.0%>` | MP Regen +1.0% | Jubah tenun wol tebal peredam hawa sihir musuh. |
| **T3** | **13** | **Silk Robe** | `DEF +15, MDF +36` | `<INT: +7>`, `<Max MP: +50>`, `<MAT: +6>`, `<MRG Plus: +1.5%>` | MP Regen +1.5% | Jubah sutra bermotif mistis yang memperluas kapasitas Mana. |
| **T4** | **14** | **Spirit Silk Robe** | `DEF +23, MDF +54` | `<INT: +11>`, `<Max MP: +75>`, `<MAT: +12>`, `<Magic Damage Reduction: +8%>` | Magic Damage Reduction +8% | Jubah sutra roh bercahaya redup penangkal serangan mantra. |
| **T5** | **15** | **Astral Robe** | `DEF +34, MDF +78` | `<INT: +16>`, `<Max MP: +110>`, `<MAT: +20>`, `<Magic Damage Reduction: +15%>` | Magic Damage Reduction +15% | Jubah konstelasi bintang penyalur energi kosmik agung. |


## 🛡️ Light Shield (Tameng Ringan & Buckler)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **16** | **Wooden Buckler** | `DEF +4` | `<VIT: +1>`, `<Guard Efficiency: +10%>`, `<Evasion: +2%>` | Guard Efficiency +10%; Evasion +2% | Perisai bundar kayu ringan untuk menangkis sabetan cepat. |
| **T2** | **17** | **Iron Buckler** | `DEF +8` | `<VIT: +2>`, `<Guard Efficiency: +15%>`, `<Evasion: +3%>` | Guard Efficiency +15%; Evasion +3% | Tameng bundar besi tempa penepis proyektil dan senjata tajam. |
| **T3** | **18** | **Steel Kite Shield** | `DEF +14` | `<VIT: +4>`, `<Guard Efficiency: +20%>`, `<Evasion: +4%>` | Guard Efficiency +20%; Evasion +4% | Tameng layang-layang baja pelindung torso dan bahu. |
| **T4** | **19** | **Mithril Wardshield** | `DEF +22` | `<VIT: +7>`, `<AGI: +2>`, `<Guard Efficiency: +25%>`, `<Evasion: +5%>` | Guard Efficiency +25%; Evasion +5% | Tameng mithril peredam benturan tanpa membebani pergelangan tangan. |
| **T5** | **20** | **Adamantite Shield** | `DEF +32` | `<VIT: +10>`, `<AGI: +3>`, `<Guard Efficiency: +35%>`, `<Evasion: +7%>` | Guard Efficiency +35%; Evasion +7% | Tameng adamantite pemantul tebasan senjata berat. |


## 🛡️ Heavy Shield (Tameng Menara & Bulwark)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **21** | **Iron Tower Shield** | `DEF +8, MDF +2` | `<VIT: +2>`, `<STR: +1>`, `<Guard Efficiency: +25%>` | Guard Efficiency +25%; Cover Chance 10% | Tameng menara besi besar penutup seluruh badan. |
| **T2** | **22** | **Steel Tower Shield** | `DEF +16, MDF +4` | `<VIT: +4>`, `<STR: +2>`, `<Guard Efficiency: +35%>` | Guard Efficiency +35%; Cover Chance 15% | Tameng baja kokoh dinding pertahanan barisan zirah berat. |
| **T3** | **23** | **Silver Bulwark** | `DEF +26, MDF +8` | `<VIT: +7>`, `<STR: +3>`, `<Guard Efficiency: +45%>` | Guard Efficiency +45%; Cover Chance 20% | Perisai besar bersepuh perak peredam sihir kegelapan. |
| **T4** | **24** | **Mithril Aegis** | `DEF +40, MDF +14` | `<VIT: +11>`, `<STR: +4>`, `<Guard Efficiency: +55%>` | Guard Efficiency +55%; Cover Chance 25% | Tameng aegis mithril benteng pelindung rekan di belakangnya. |
| **T5** | **25** | **Adamantite Bastion** | `DEF +58, MDF +22` | `<VIT: +16>`, `<STR: +6>`, `<Max SP: +30>`, `<Guard Efficiency: +70%>` | Guard Efficiency +70%; Cover Chance 30% | Bastion adamantite dinding pertahanan absolut tak tergoyahkan. |


## 🛡️ Heavy Helm (Helm Besi & Pelindung Kepala Berat)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **26** | **Iron Helm** | `DEF +3` | `<VIT: +1>`, `<STR: +1>` | Head Armor | Helm besi pelindung kepala prajurit infanteri. |
| **T2** | **27** | **Steel Helm** | `DEF +6` | `<VIT: +2>`, `<STR: +1>` | Head Armor | Helm baja tertutup dengan pelindung hidung dan pipi. |
| **T3** | **28** | **Silver Helm** | `DEF +10, MDF +3` | `<VIT: +4>`, `<STR: +2>` | Head Armor; Mental Resistance +10% | Helm ksatria perak penolak pengaruh kutukan mental. |
| **T4** | **29** | **Mithril Helm** | `DEF +15, MDF +5` | `<VIT: +6>`, `<STR: +3>` | Head Armor | Pelindung kepala mithril berbobot ringan berdaya redam tinggi. |
| **T5** | **30** | **Adamantite Helm** | `DEF +22, MDF +8` | `<VIT: +9>`, `<STR: +5>`, `<Physical Damage Reduction: +4%>` | Physical Damage Reduction +4% | Helm perang adamantite kebal retakan benturan tumpul. |


## 🛡️ Light Cap (Topi Kulit & Tudung Gesit)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **31** | **Leather Cap** | `DEF +2` | `<AGI: +1>`, `<DEX: +1>`, `<Evasion: +1%>` | Evasion +1% | Topi kulit sederhana pelindung kepala dari panas dan ranting. |
| **T2** | **32** | **Hard Leather Cap** | `DEF +4` | `<AGI: +2>`, `<DEX: +1>`, `<Evasion: +2%>` | Evasion +2% | Penutup kepala kulit tebal pembantu fokus pandangan pemburu. |
| **T3** | **33** | **Beast Hide Cap** | `DEF +7` | `<AGI: +3>`, `<DEX: +2>`, `<Evasion: +3%>` | Evasion +3% | Topi bulu hewan buas penajam naluri pendengaran di hutan. |
| **T4** | **34** | **Drake Cap** | `DEF +11` | `<AGI: +5>`, `<DEX: +3>`, `<Evasion: +4%>`, `<Action Speed: +1>` | Evasion +4%; Action Speed +1 | Tudung sisik naga lentur penunjang manuver akrobatik. |
| **T5** | **35** | **Dragon Crest** | `DEF +16` | `<AGI: +7>`, `<DEX: +5>`, `<Evasion: +6%>`, `<Action Speed: +2>` | Evasion +6%; Action Speed +2 | Mahkota sisik naga agung lambang penguasa rimba lincah. |


## 🛡️ Magic Hood (Tudung Magis & Mahkota Sihir)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **36** | **Linen Hood** | `MDF +3` | `<INT: +1>`, `<Max MP: +8>` | Head Armor | Tudung kepala linen penyejuk pikiran praktisi sihir pemula. |
| **T2** | **37** | **Wool Hood** | `MDF +6` | `<INT: +2>`, `<Max MP: +16>` | Head Armor | Tudung wol tenun pengumpul konsentrasi meditasi energi batin. |
| **T3** | **38** | **Silk Hood** | `MDF +10` | `<INT: +4>`, `<Max MP: +25>`, `<MAT: +2>` | Head Armor | Tudung sutra bersulam benang perak penampung cadangan Mana. |
| **T4** | **39** | **Spirit Circlet** | `MDF +15` | `<INT: +6>`, `<Max MP: +40>`, `<MAT: +5>` | Head Armor | Mahkota lingkaran perak pemurni aliran mantra ke otak. |
| **T5** | **40** | **Astral Crown** | `MDF +22` | `<INT: +9>`, `<Max MP: +60>`, `<MAT: +8>` | Head Armor | Mahkota bintang permata pembuka persepsi sihir kosmis agung. |


## 🛡️ Heavy Greaves (Pelindung Kaki Pelat Besi)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **41** | **Iron Greaves** | `DEF +3` | `<VIT: +1>` | Boots/Greaves | Pelindung tulang kering dari lempeng besi sederhana. |
| **T2** | **42** | **Steel Greaves** | `DEF +6` | `<VIT: +2>` | Boots/Greaves | Sepatu pelindung kaki baja penopang kuda-kuda bertahan. |
| **T3** | **43** | **Silver Greaves** | `DEF +10, MDF +2` | `<VIT: +4>`, `<STR: +1>` | Boots/Greaves | Greaves perak yang memancarkan kestabilan pijakan di tanah. |
| **T4** | **44** | **Mithril Greaves** | `DEF +15, MDF +4` | `<VIT: +6>`, `<STR: +2>` | Boots/Greaves | Pelindung kaki mithril kokoh yang tidak memperlambat lari. |
| **T5** | **45** | **Adamantite Greaves** | `DEF +22, MDF +6` | `<VIT: +9>`, `<STR: +4>` | Boots/Greaves | Sepatu pelat adamantite penancap pijakan tak tergoyahkan. |


## 🛡️ Light Boots (Sepatu Bot Kulit Berkelincahan)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **46** | **Leather Boots** | `DEF +2` | `<AGI: +1>`, `<Action Speed: +1>` | Action Speed +1 | Sepatu bot kulit bersol empuk untuk melangkah tanpa derap. |
| **T2** | **47** | **Hard Leather Boots** | `DEF +4` | `<AGI: +2>`, `<Action Speed: +1>`, `<Evasion: +1%>` | Action Speed +1; Evasion +1% | Sepatu bot kulit tebal penjelajah medan berbatu terjal. |
| **T3** | **48** | **Beast Boots** | `DEF +7` | `<AGI: +3>`, `<DEX: +1>`, `<Action Speed: +2>`, `<Evasion: +2%>` | Action Speed +2; Evasion +2% | Sepatu kulit monster pencakar yang memberi cengkeraman kokoh. |
| **T4** | **49** | **Drake Boots** | `DEF +11` | `<AGI: +5>`, `<DEX: +2>`, `<Action Speed: +3>`, `<Evasion: +3%>` | Action Speed +3; Evasion +3% | Sepatu sisik naga berdaya tolak tinggi untuk lompatan gesit. |
| **T5** | **50** | **Dragon Striders** | `DEF +16` | `<AGI: +7>`, `<DEX: +4>`, `<Action Speed: +4>`, `<Evasion: +5%>` | Action Speed +4; Evasion +5% | Sepatu bot legendaris pelari angin berkecepatan bayangan. |


## 🛡️ Magic Shoes (Sandal & Selop Kain Bertapa)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **51** | **Linen Shoes** | `MDF +2` | `<INT: +1>`, `<MRG Plus: +0.2%>` | MP Regen +0.2% | Sandal kain ringan penyerap hawa dingin tanah saat merapal. |
| **T2** | **52** | **Wool Shoes** | `MDF +5` | `<INT: +1>`, `<AGI: +1>`, `<MRG Plus: +0.4%>` | MP Regen +0.4% | Sepatu wol berinsulasi magis penjaga keseimbangan fokus. |
| **T3** | **53** | **Silk Slippers** | `MDF +8` | `<INT: +2>`, `<AGI: +2>`, `<MRG Plus: +0.6%>` | MP Regen +0.6% | Selop sutra bersulam rune pengalir Mana dari tanah ke tubuh. |
| **T4** | **54** | **Spirit Treads** | `MDF +12` | `<INT: +4>`, `<AGI: +3>`, `<Action Speed: +2>` | Action Speed +2 | Sepatu arwah yang melangkah tanpa menyentuh debu tanah. |
| **T5** | **55** | **Astral Sandals** | `MDF +18` | `<INT: +6>`, `<AGI: +5>`, `<Action Speed: +3>` | Action Speed +3 | Sandal kosmik pembuat pemakainya melayang di atas jebakan. |


## 🛡️ Accessories (Cincin Permata & Jimat Tempur Dasar)

| Tier | ID | Nama Perlengkapan | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **56** | **Ruby Ring** | `Stat Spesial` | `<STR: +3>` | Physical Boost | Cincin permata delima peniup kobaran daya serang fisik. |
| **T1** | **57** | **Sapphire Ring** | `Stat Spesial` | `<INT: +3>` | Magic Boost | Cincin safir biru penyejuk dan penguat konsentrasi sihir. |
| **T1** | **58** | **Emerald Ring** | `Stat Spesial` | `<DEX: +3>`, `<Hit Rate: +5%>`, `<Critical Rate: +2%>` | Hit +5%; Crit +2% | Cincin zamrud hijau penajam akurasi bidikan dan kejelian. |
| **T1** | **59** | **Topaz Ring** | `DEF +3` | `<VIT: +3>` | Defense Boost | Cincin topaz kuning pengeras ketahanan raga dan daya tahan tubuh. |
| **T1** | **60** | **Amethyst Ring** | `Stat Spesial` | `<AGI: +3>`, `<Evasion: +3%>` | Evasion +3% | Cincin kecubung ungu pemacu refleks dan kecepatan giliran. |
| **T1** | **61** | **Diamond Ring** | `Stat Spesial` | `<LUK: +3>`, `<Critical Rate: +5%>` | Crit +5% | Cincin berlian murni pemikat keberuntungan dan titik vital. |
| **T2** | **62** | **Warrior Pendant** | `Stat Spesial` | `<STR: +2>`, `<VIT: +2>`, `<Max SP: +25>` | Max SP +25 | Liontin perunggu ksatria penambah cadangan stamina tempur. |
| **T2** | **63** | **Mage Pendant** | `MDF +5` | `<INT: +2>`, `<MDF: +5>`, `<Max MP: +25>` | Max MP +25 | Jimat perak penyihir pelindung dan penambah kapasitas Mana. |
| **T2** | **64** | **Scout Talisman** | `Stat Spesial` | `<DEX: +2>`, `<AGI: +2>`, `<Action Speed: +2>` | Action Speed +2 | Talisman bulu elang pemasti langkah cepat pengintai. |
| **T2** | **65** | **Guardian Charm** | `DEF +4` | `<VIT: +4>`, `<Guard Efficiency: +15%>` | Guard Efficiency +15% | Jimat perisai kecil pelipatganda ketahanan saat aksi bertahan. |


---

# BAGIAN II: PERLENGKAPAN KHUSUS FAKSI & WILAYAH (REGIONAL & FACTION SETS)

| Tier | ID | Nama Perlengkapan | Kategori Slot | Stat Utama | Base Stat Notetags | Efek & Sinergi | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---: | :---| :---| :---|
| **T1** | **66** | **Mandalagiri Guard Helm** | `Helm` | `DEF +4` | `<VIT: +1>`, `<STR: +1>`, `<NUSV Set: Mandalagiri>` | Head Armor; Set Mandalagiri (1/5) | Helm prajurit akademi militer Mandala beremblem gunung. |
| **T1** | **67** | **Mandalagiri Steel Brigandine** | `Armor (Body)` | `DEF +12` | `<VIT: +2>`, `<STR: +1>`, `<Max SP: +10>`, `<Action Speed: -1>`, `<NUSV Set: Mandalagiri>` | Body Armor; Set Mandalagiri (1/5) | Baju zirah lempeng baja tempaan standar garnisun Mandala. |
| **T1** | **68** | **Mandalagiri Iron Greaves** | `Boots` | `DEF +4` | `<VIT: +1>`, `<NUSV Set: Mandalagiri>` | Boots; Set Mandalagiri (1/5) | Pelindung kaki besi kokoh penopang dinding pertahanan ksatria. |
| **T1** | **69** | **Mandalagiri Crest Shield** | `Secondary Weapon (Shield)` | `DEF +6` | `<VIT: +1>`, `<Guard Efficiency: +15%>`, `<Evasion: +2%>`, `<NUSV Set: Mandalagiri>` | Shield; Set Mandalagiri (1/5) | Tameng lambang kerajaan penahan gempuran garis depan. |
| **T1** | **70** | **Mandalagiri Officer Insignia** | `Accessory` | `DEF +2` | `<VIT: +1>`, `<NUSV Set: Mandalagiri>` | Accessory; Set Mandalagiri (1/5); Taunt Rate +15% | Lencana perwira Mandala pemancing perhatian musuh ke diri sendiri. |
| **T2** | **71** | **Loka Cakra Scholar Hood** | `Helm` | `MDF +6` | `<INT: +3>`, `<NUSV Set: Loka Cakra>` | Head Armor; Set Loka Cakra (1/4) | Tudung cendekiawan periset teknologi pengalir energi hayat. |
| **T2** | **72** | **Loka Cakra Research Robe** | `Armor (Body)` | `DEF +8, MDF +20` | `<INT: +4>`, `<Max MP: +30>`, `<Magic Damage Reduction: +5%>`, `<NUSV Set: Loka Cakra>` | Body Armor; Set Loka Cakra (1/4) | Jubah peneliti sihir berserat netralisir radiasi Mana. |
| **T2** | **73** | **Loka Cakra Scholar Treads** | `Boots` | `MDF +4` | `<INT: +2>`, `<AGI: +1>`, `<NUSV Set: Loka Cakra>` | Boots; Set Loka Cakra (1/4) | Alas kaki berinsulasi khusus lantai laboratorium sihir Loka Cakra. |
| **T2** | **74** | **Ambang Hayat Stabilizer Ring** | `Accessory` | `MDF +5` | `<INT: +3>`, `<VIT: +2>`, `<NUSV Set: Loka Cakra>` | Accessory; Set Loka Cakra (1/4); Anti-Backfire | Cincin pengaman ciptaan periset agar tubuh tak mati saat kehabisan MP. |
| **T2** | **75** | **Outcast Desert Cowl** | `Helm` | `DEF +3` | `<AGI: +2>`, `<DEX: +1>`, `<Evasion: +3%>`, `<NUSV Set: Cakrawala Outcast>` | Head Armor; Set Cakrawala (1/4) | Kerudung penutup wajah penangkal badai pasir tajam Cakrawala. |
| **T2** | **76** | **Outcast Leather Jerkin** | `Armor (Body)` | `DEF +16` | `<AGI: +4>`, `<DEX: +2>`, `<Evasion: +4%>`, `<NUSV Set: Cakrawala Outcast>` | Body Armor; Set Cakrawala (1/4) | Baju kulit penyamun gurun yang sangat tipis namun liat. |
| **T2** | **77** | **Outcast Dune Striders** | `Boots` | `DEF +3` | `<AGI: +3>`, `<LUK: +1>`, `<Action Speed: +2>`, `<NUSV Set: Cakrawala Outcast>` | Boots; Set Cakrawala (1/4) | Sepatu kulit pasir anti-amblas untuk penyergapan karavan kilat. |
| **T2** | **78** | **Scorpion Eye Charm** | `Accessory` | `Stat Spesial` | `<DEX: +2>`, `<LUK: +3>`, `<Critical Rate: +5%>`, `<NUSV Set: Cakrawala Outcast>` | Accessory; Set Cakrawala (1/4) | Jimat capit kalajengking pemandu serangan ke urat nadi musuh. |
| **T3** | **79** | **Sylvana Camouflage Robe** | `Armor (Body)` | `DEF +26, MDF +15` | `<AGI: +6>`, `<DEX: +4>`, `<Evasion: +6%>`, `<NUSV Set: Sylvana>` | Body Armor; Set Sylvana (1/4) | Jubah tenun sutra jaring cahaya perak yang membaur dengan bayangan pohon. |
| **T3** | **80** | **Sylvana Leafstriders** | `Boots` | `DEF +6` | `<AGI: +4>`, `<DEX: +3>`, `<Action Speed: +3>`, `<NUSV Set: Sylvana>` | Boots; Set Sylvana (1/4) | Sepatu bot daun sutra Asrivana yang melangkah tanpa mematahkan ranting. |
| **T3** | **81** | **Sylvana Silverleaf Brooch** | `Accessory` | `Stat Spesial` | `<DEX: +4>`, `<AGI: +4>`, `<Evasion: +4%>`, `<NUSV Set: Sylvana>` | Accessory; Set Sylvana (1/4) | Bros daun perak Asrivana penyembunyikan hawa keberadaan pemakai. |
| **T3** | **82** | **Brahma-Kera Wira Harness** | `Armor (Body)` | `DEF +24` | `<STR: +5>`, `<AGI: +5>`, `<Max SP: +25>`, `<NUSV Set: Brahma-Kera>` | Body Armor; Set Brahma-Kera (1/4) | Sabuk kain lilit petarung tebing Hanorok penguat otot dada. |
| **T3** | **83** | **Prasasti Cliff Wraps** | `Boots` | `DEF +5` | `<AGI: +4>`, `<STR: +3>`, `<NUSV Set: Brahma-Kera>` | Boots; Set Brahma-Kera (1/4) | Lilitan kaki kain cakar penjaga kestabilan di bibir jurang terjal. |
| **T3** | **84** | **Prasasti Cakar Amulet** | `Accessory` | `Stat Spesial` | `<STR: +4>`, `<LUK: +4>`, `<Critical Damage: +15%>`, `<NUSV Set: Brahma-Kera>` | Accessory; Set Brahma-Kera (1/4) | Liontin lempeng batu bertorehkan teknik rahasia leluhur Karuhun. |
| **T3** | **85** | **Scroll of Dharma-Wira** | `Relic` | `DEF +2, MDF +2` | `<NUSV Equip Slot: Relic>`, `<STR: +3>`, `<VIT: +3>`, `<NUSV Set: Brahma-Kera>` | Relic; Counter Chance +10%; Set Brahma-Kera (1/4) | Gulungan taktik perang suci pemandu serangan balasan spontan. |
| **T3** | **86** | **Agnigarba Spiked Hornhelm** | `Helm` | `DEF +10` | `<VIT: +4>`, `<STR: +4>`, `<NUSV Set: Agnigarba>` | Head Armor; Set Agnigarba (1/5) | Helm tanduk kambing gunung bertatahkan besi hitam karya Grok. |
| **T3** | **87** | **Agnigarba Forged Warplate** | `Armor (Body)` | `DEF +40` | `<VIT: +8>`, `<STR: +5>`, `<Max SP: +35>`, `<Action Speed: -3>`, `<NUSV Set: Agnigarba>` | Body Armor; Fire Resistance +20%; Set Agnigarba (1/5) | Zirah pelat tempaan tungku magma gua Agnigarba tahan lelehan lahar. |
| **T3** | **88** | **Agnigarba Smelter Greaves** | `Boots` | `DEF +9` | `<VIT: +4>`, `<STR: +3>`, `<NUSV Set: Agnigarba>` | Boots; Set Agnigarba (1/5) | Sepatu greaves pelebur besi tahan injakan bara batuan vulkanik. |
| **T3** | **89** | **Agnigarba Hearth Bulwark** | `Secondary Weapon (Shield)` | `DEF +28, MDF +8` | `<VIT: +8>`, `<STR: +3>`, `<Guard Efficiency: +45%>`, `<NUSV Set: Agnigarba>` | Shield; Set Agnigarba (1/5) | Tameng dinding tungku pemantul hawa panas dan sabetan senjata. |
| **T3** | **90** | **Troliogoro Cairn Totem** | `Accessory` | `DEF +6` | `<VIT: +5>`, `<STR: +4>`, `<Physical Damage Reduction: +5%>`, `<NUSV Set: Agnigarba>` | Accessory; Set Agnigarba (1/5) | Totem tumpukan batu suci penghormatan roh Vriskapala pelindung raga. |
| **T4** | **91** | **Biksu Cahaya Ascetic Robe** | `Armor (Body)` | `DEF +22, MDF +55` | `<INT: +10>`, `<VIT: +6>`, `<Max MP: +70>`, `<NUSV Set: Biksu Cahaya>` | Body Armor; Set Biksu Cahaya (1/4) | Jubah pertapa suci peziarah kuil Amarta penangkal segala kotoran batin. |
| **T4** | **92** | **Biksu Linen Footwraps** | `Boots` | `MDF +12` | `<AGI: +6>`, `<INT: +5>`, `<Action Speed: +3>`, `<Evasion: +5%>`, `<NUSV Set: Biksu Cahaya>` | Boots; Set Biksu Cahaya (1/4) | Lilitan kaki kain suci para penjaga ritual mata air abadi. |
| **T4** | **93** | **Padusan Rosary Beads** | `Accessory` | `MDF +10` | `<INT: +6>`, `<VIT: +6>`, `<HRG Plus: +1%>`, `<MRG Plus: +1%>`, `<NUSV Set: Biksu Cahaya>` | Accessory; HP/MP Regen +1%; Set Biksu Cahaya (1/4) | Untaian biji suci pengalir berkah pemulihan raga tanpa henti. |
| **T4** | **94** | **Vessel of Padusan Sacred Water** | `Relic` | `DEF +5, MDF +5` | `<NUSV Equip Slot: Relic>`, `<INT: +8>`, `<VIT: +8>`, `<NUSV Set: Biksu Cahaya>` | Relic; Healing Boost +25%; Set Biksu Cahaya (1/4) | Kendi perak kecil pembawa air suci pembersih segala mara bahaya. |
| **T4** | **95** | **Garuda Skyward Circlet** | `Helm` | `DEF +8` | `<AGI: +7>`, `<DEX: +5>`, `<Action Speed: +3>`, `<Evasion: +5%>`, `<NUSV Set: Sayap Garuda>` | Head Armor; Set Sayap Garuda (1/5) | Mahkota bulu elang emas penajam pandangan melintasi awan tebal. |
| **T4** | **96** | **Sayap Garuda Golden Feather Mail** | `Armor (Body)` | `DEF +38` | `<AGI: +12>`, `<DEX: +7>`, `<Evasion: +10%>`, `<Element Amplify Wind: +50%>`, `<NUSV Set: Sayap Garuda>` | Body Armor; Wind Amplify +50%; Set Sayap Garuda (1/5) | Baju zirah anyaman bulu emas prajurit langit pimpinan Jatayu. |
| **T4** | **97** | **Garuda Skyclaw Greaves** | `Boots` | `DEF +8` | `<AGI: +8>`, `<DEX: +4>`, `<Action Speed: +5>`, `<NUSV Set: Sayap Garuda>` | Boots; Action Speed +5; Set Sayap Garuda (1/5) | Pelindung cakar emas untuk mendarat dan meluncur cepat di udara. |
| **T4** | **98** | **Garuda Gale Buckler** | `Secondary Weapon (Shield)` | `DEF +18` | `<AGI: +6>`, `<VIT: +5>`, `<Guard Efficiency: +25%>`, `<Evasion: +8%>`, `<NUSV Set: Sayap Garuda>` | Shield; Set Sayap Garuda (1/5) | Tameng bundar pembelok hujan panah dengan kibasan pusaran angin. |
| **T4** | **99** | **Sayap Garuda Golden Pin** | `Accessory` | `Stat Spesial` | `<AGI: +8>`, `<DEX: +5>`, `<NUSV Set: Sayap Garuda>` | Accessory; Set Sayap Garuda (1/5) | Sematan bulu sayap kencana lambang kehormatan tertinggi angkasa. |
| **T5** | **100** | **Senopati Halo Helm** | `Helm` | `DEF +18, MDF +10` | `<VIT: +8>`, `<STR: +6>`, `<NUSV Set: Senopati Prabha>` | Head Armor; Set Senopati Prabha (1/5) | Helm fajar bermahkota halo cahaya suci penjaga kewibawaan komandan. |
| **T5** | **101** | **Senopati Dawnplate** | `Armor (Body)` | `DEF +82, MDF +26` | `<VIT: +16>`, `<STR: +8>`, `<Max SP: +60>`, `<Physical Damage Reduction: +12%>`, `<NUSV Set: Senopati Prabha>` | Body Armor; Physical Damage Reduction +12%; Set Senopati Prabha (1/5) | Zirah pelat terkuat armada Prabha pelindung suci seluruh alam fana. |
| **T5** | **102** | **Senopati Dawn Greaves** | `Boots` | `DEF +16, MDF +8` | `<VIT: +6>`, `<STR: +5>`, `<Action Speed: +2>`, `<NUSV Set: Senopati Prabha>` | Boots; Set Senopati Prabha (1/5) | Sepatu zirah suci yang melangkah seringan sinar mentari pagi. |
| **T5** | **103** | **Senopati Dawnshield** | `Secondary Weapon (Shield)` | `DEF +60, MDF +24` | `<VIT: +16>`, `<STR: +6>`, `<Max SP: +40>`, `<Guard Efficiency: +75%>`, `<NUSV Set: Senopati Prabha>` | Shield; Guard Efficiency +75%; Set Senopati Prabha (1/5) | Perisai fajar pelindung agung penyerap gempuran kegelapan iblis. |
| **T5** | **104** | **Halo of Senopati Prabha** | `Accessory` | `DEF +6, MDF +6` | `<VIT: +8>`, `<STR: +8>`, `<NUSV Set: Senopati Prabha>` | Accessory; Set Senopati Prabha (1/5) | Lingkaran suci anugerah sang panglima pengonversi luka raga jadi tenaga. |
| **T5** | **105** | **Prabha Suci Archmage Circlet** | `Helm` | `MDF +20` | `<INT: +8>`, `<LUK: +6>`, `<NUSV Set: Prabha Suci>` | Head Armor; Set Prabha Suci (1/4) | Circlet emas putih penyimpan rahasia ilmu sihir cahaya tertinggi. |
| **T5** | **106** | **Prabha Suci Archmage Robe** | `Armor (Body)` | `DEF +32, MDF +80` | `<INT: +16>`, `<VIT: +8>`, `<Max MP: +120>`, `<Magic Damage Reduction: +18%>`, `<NUSV Set: Prabha Suci>` | Body Armor; Magic Damage Reduction +18%; Set Prabha Suci (1/4) | Jubah keagungan pendeta agung penyalur berkah cahaya Sang Hyang. |
| **T5** | **107** | **Prabha Suci Silk Sandals** | `Boots` | `MDF +16` | `<INT: +6>`, `<AGI: +6>`, `<MRG Plus: +2%>`, `<NUSV Set: Prabha Suci>` | Boots; MP Regen +2%; Set Prabha Suci (1/4) | Sandal sutra cahaya pemulih konsentrasi batin setiap kali berpijak. |
| **T5** | **108** | **Pendant of Jnanaprabha** | `Accessory` | `MDF +15` | `<INT: +10>`, `<LUK: +8>`, `<NUSV Set: Prabha Suci>` | Accessory; Set Prabha Suci (1/4) | Liontin kebijaksanaan penasihat sihir pelipatganda daya mantra suci. |
| **T5** | **109** | **Adamantite Dragonscale Ring** | `Accessory` | `DEF +25` | `<VIT: +14>`, `<STR: +8>`, `<Physical Damage Reduction: +12%>`, `<NUSV Set: Dragon Council>` | Accessory; Physical DR +12%; Set Agnitra (1/6) | Cincin sisik naga klan Adamantite pengeras raga bagai gunung batu. |
| **T5** | **110** | **Mithril Dragonwing Charm** | `Accessory` | `Stat Spesial` | `<AGI: +14>`, `<DEX: +8>`, `<Action Speed: +6>`, `<Evasion: +8%>`, `<NUSV Set: Dragon Council>` | Accessory; Action Speed +6; Set Agnitra (1/6) | Jimat sayap naga klan Mithril penembus kecepatan batas angin. |
| **T5** | **111** | **Silver Wyrm Fang Pendant** | `Accessory` | `Stat Spesial` | `<INT: +14>`, `<LUK: +8>`, `<Magic Penetration: +20%>`, `<NUSV Set: Dragon Council>` | Accessory; Magic Penetration +20%; Set Agnitra (1/6) | Taring wyrm perak klan Silver peremuk dinding pertahanan mantra musuh. |
| **T5** | **112** | **Orichalcum Dragonheart Signet** | `Accessory` | `Stat Spesial` | `<STR: +15>`, `<VIT: +12>`, `<NUSV Set: Dragon Council>` | Accessory; Max HP +250; Set Agnitra (1/6) | Cincin stempel klan Orichalcum pemompa darah naga bersuhu lahar. |
| **T5** | **113** | **Agnitra Molten Core** | `Relic` | `Stat Spesial` | `<NUSV Equip Slot: Relic>`, `<STR: +10>`, `<INT: +10>`, `<NUSV Set: Dragon Council>` | Relic; Fire Infusion; Set Agnitra (1/6) | Inti magma kawah Mahasvara yang menyelimuti bilah dengan api purba. |
| **T5** | **114** | **Fang of the Primal Wyrm** | `Relic` | `Stat Spesial` | `<NUSV Equip Slot: Relic>`, `<STR: +12>`, `<DEX: +8>`, `<Armor Penetration: +25%>`, `<NUSV Set: Dragon Council>` | Relic; Armor Piercing +25%; Set Agnitra (1/6) | Taring naga tetua pertama yang merobek segala jenis zirah di dunia. |
| **T5** | **115** | **Drahkthar Dread Helm** | `Helm` | `DEF +16` | `<STR: +8>`, `<LUK: +6>`, `<NUSV Set: Drahkthar>` | Head Armor; Set Drahkthar (1/5) | Helm bertanduk iblis penyebar teror keputusasaan di medan tempur. |
| **T5** | **116** | **Drahkthar Blood Carapace** | `Armor (Body)` | `DEF +84` | `<STR: +16>`, `<VIT: +10>`, `<Max SP: +50>`, `<Physical Damage Reduction: +12%>`, `<NUSV Set: Drahkthar>` | Body Armor; Set Drahkthar (1/5) | Karapas berlumur darah paktum iblis peminum jiwa musuh yang terluka. |
| **T5** | **117** | **Drahkthar Spiked Greaves** | `Boots` | `DEF +15` | `<STR: +6>`, `<AGI: +6>`, `<NUSV Set: Drahkthar>` | Boots; Set Drahkthar (1/5) | Sepatu besi berduri berkarat penyobek tubuh lawan di tanah. |
| **T5** | **118** | **Drahkthar Bone Bulwark** | `Secondary Weapon (Shield)` | `DEF +58` | `<VIT: +14>`, `<STR: +8>`, `<Guard Efficiency: +65%>`, `<NUSV Set: Drahkthar>` | Shield; Damage Reflection 25%; Set Drahkthar (1/5) | Tameng tulang berhawa jahat pemantul seperempat luka fisik musuh. |
| **T5** | **119** | **Seal of the 7 Sins** | `Accessory` | `Stat Spesial` | `<STR: +8>`, `<INT: +8>`, `<LUK: +8>`, `<NUSV Set: Drahkthar>` | Accessory; Berserk on Low HP; Set Drahkthar (1/5) | Meterai dosa Raksamala pemantik amukan kegelapan saat di ambang maut. |
| **T5** | **120** | **Uru Shroud Vestment** | `Armor (Body)` | `DEF +28, MDF +76` | `<INT: +14>`, `<AGI: +10>`, `<LUK: +10>`, `<Magic Evasion: +15%>`, `<NUSV Set: Ilusi Uru>` | Body Armor; Magic Evasion +15%; Set Ilusi Uru (1/3) | Jubah kabut reruntuhan tenggelam pembuat wujud pemakai memudar. |
| **T5** | **121** | **Uru Voidstriders** | `Boots` | `MDF +18` | `<AGI: +10>`, `<INT: +8>`, `<Action Speed: +4>`, `<Evasion: +8%>`, `<NUSV Set: Ilusi Uru>` | Boots; Action Speed +4; Set Ilusi Uru (1/3) | Sepatu pengelana kehampaan yang berpijak tanpa menyentuh dimensi fana. |
| **T5** | **122** | **Eye of the Lost Uru** | `Relic` | `DEF +8, MDF +8` | `<NUSV Equip Slot: Relic>`, `<INT: +12>`, `<LUK: +12>`, `<NUSV Set: Ilusi Uru>` | Relic; True Sight (Pierce All Illusions); Set Ilusi Uru (1/3) | Mata batu purba penyingkap seluruh rahasia kelemahan makhluk semesta. |


---

# BAGIAN III: PERLENGKAPAN PELINDUNG PUNCAK (DEDICATED TIER APEX / MYTHIC TABLES)

| Tier | ID | Nama Perlengkapan Apex | Kategori Slot | Stat Utama | Base Stat Notetags | Efek Puncak & Mitigasi | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---: | :---| :---| :---|
| **APEX** | **123** | **Prabha Dawnplate** | `Armor (Body)` | `DEF +120, MDF +45` | `<VIT: +24>`, `<STR: +10>`, `<Max HP: +200>`, `<Max SP: +80>`, `<Physical Damage Reduction: +18%>`, `<HRG Plus: +3%>` | Body Armor; HP Regen +3%; Phys DR +18% | Baju zirah agung fajar suci perlindungan tertinggi para ksatria dewa. |
| **APEX** | **124** | **Shadow Walker Garb** | `Armor (Body)` | `DEF +86` | `<AGI: +18>`, `<DEX: +10>`, `<Critical Rate: +10%>`, `<Evasion: +15%>` | Body Armor; Evasion +15%; Crit +10% | Zirah tenun bayangan malam pembuat pemakainya lenyap dari dunia fana. |
| **APEX** | **125** | **Rootsilk Vestment** | `Armor (Body)` | `DEF +50, MDF +110` | `<INT: +24>`, `<VIT: +8>`, `<Max MP: +200>`, `<Magic Damage Reduction: +22%>` | Body Armor; Magic DR +22%; Debuff Immunity | Jubah akar sutra primal Maharuha kebal terhadap segala kutukan semesta. |
| **APEX** | **126** | **Prabha Aegis Shield** | `Secondary Weapon (Shield)` | `DEF +84, MDF +35` | `<VIT: +24>`, `<STR: +10>`, `<Max SP: +50>`, `<Guard Efficiency: +100%>` | Heavy Shield; Guard Efficiency +100% | Perisai fajar pelindung mutlak peniup mundur segala mara bahaya. |
| **APEX** | **127** | **Aegis of the Sky Sentinel** | `Secondary Weapon (Shield)` | `DEF +45` | `<VIT: +14>`, `<AGI: +12>`, `<Guard Efficiency: +50%>`, `<Evasion: +12%>` | Light Shield; Guard Efficiency +50%; Evasion +12% | Tameng ringan sayap elang suci penghembus badai penolak serangan. |
| **APEX** | **128** | **Heart of the World Tree** | `Relic` | `DEF +12, MDF +12` | `<NUSV Equip Slot: Relic>`, `<VIT: +12>`, `<INT: +12>` | Relic; Auto-Revive Sekutu Sekali per Tempur | Jantung kehidupan Maharuha pemangkit seluruh sekutu dari kematian. |
| **APEX** | **129** | **Crown of Sang Hyang Cahaya** | `Relic` | `MDF +35` | `<NUSV Equip Slot: Relic>`, `<INT: +15>`, `<LUK: +15>` | Relic; Double Cast Healing Spells | Mahkota cahaya abadi pencipta berkah kesembuhan tanpa jeda waktu. |
| **APEX** | **130** | **Eye of Kala Laksana** | `Relic` | `Stat Spesial` | `<NUSV Equip Slot: Relic>`, `<AGI: +15>`, `<LUK: +15>`, `<Critical Rate: +15%>`, `<Evasion: +15%>` | Relic; Preemptive Strike 100%; Crit +15% | Mata sang waktu penembus takdir dan penyingkap celah maut lawan. |

