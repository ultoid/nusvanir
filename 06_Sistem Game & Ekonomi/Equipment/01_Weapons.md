---
title: Weapons_Database
tags:
  - Sistem_Game_Ekonomi
  - Equipment
  - Weapon_Database
  - Turn_Based_RPG
---

# ⚔️ Database Perlengkapan: Weapons (Senjata Petualang)

Dokumen ini memuat seluruh **96 Senjata Resmi** di dunia Nusvanir yang telah terkalibrasi ke dalam sistem **Turn-Based RPG**, mengacu pada [nusvanir-combat-stats/SKILL.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/.agents/skills/nusvanir-combat-stats/SKILL.md).

> [!NOTE]
> **Struktur Senjata Nusvanir:**
> - **10 Tipe Senjata Resmi:** Long Sword (2H), Sword (1H), Gloves (1H), Spear (1H), Axe (1H), Staff (1H), Rune (1H), Long Bow (2H), Crossbow (1H), Dagger (1H).
> - **Sistem Hand Slot:** `1H Primary` dapat dipadukan dengan tameng/offhand di slot Secondary; `2H Primary` otomatis menyegel slot secondary.
> - **6 Tingkat Rarity:** ⚪ Common (Tier 1), 🟢 Uncommon (Tier 2), 🔵 Rare (Tier 3), 🟣 Epic (Tier 4), 🟡 Legendary (Tier 5), 🔴 Mythic (Tier Apex).

---

# BAGIAN I: SENJATA DASAR (BASE WEAPONS — TIER 1 S/D TIER 5)

## 🗡️ Tipe 01. Long Sword (2H)

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **01** | **Iron Greatsword** | `ATK +30` | `<STR: +2>`, `<Action Speed: -2>` | 2H; Action Speed -2 | Pedang besar dua tangan tempaan besi standar petualang. |
| **T2** | **02** | **Steel Greatsword** | `ATK +48` | `<STR: +4>`, `<Max SP: +10>`, `<Action Speed: -3>` | 2H; Action Speed -3 | Pedang tebas baja kokoh dengan bilah lebih berat dan padat. |
| **T3** | **03** | **Silver Greatsword** | `ATK +72` | `<STR: +7>`, `<Max SP: +15>`, `<Action Speed: -4>` | 2H; Action Speed -4; Anti-Undead | Pedang perak murni yang sangat tajam dan ditakuti makhluk halus. |
| **T4** | **04** | **Mithril Greatsword** | `ATK +105` | `<STR: +11>`, `<Max SP: +25>`, `<Critical Damage: +10%>`, `<Action Speed: -3>` | 2H; Action Speed -3; Ringan | Bilah mithril ringan yang melipatgandakan daya tebas fisik. |
| **T5** | **05** | **Adamantite Greatsword** | `ATK +150` | `<STR: +16>`, `<Max SP: +40>`, `<Critical Damage: +15%>`, `<Action Speed: -5>`, `<Armor Penetration: +10%>` | 2H; Action Speed -5; Armor Piercing +10% | Pedang terberat dari bijih adamantite penembus zirah baja. |


## 🗡️ Tipe 02. Sword

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **06** | **Iron Sword** | `ATK +22` | `<STR: +1>`, `<VIT: +1>` | 1H Primary | Pedang satu tangan seimbang standar prajurit gilda. |
| **T2** | **07** | **Steel Sword** | `ATK +36` | `<STR: +3>`, `<VIT: +2>` | 1H Primary | Pedang baja tempaan halus dengan bilah tajam dan kokoh. |
| **T3** | **08** | **Silver Sword** | `ATK +56` | `<STR: +5>`, `<VIT: +3>`, `<LUK: +2>` | 1H Primary; Anti-Demonic | Pedang bersepuh perak murni penangkal kutukan dan siluman. |
| **T4** | **09** | **Mithril Sword** | `ATK +82` | `<STR: +8>`, `<VIT: +4>`, `<Critical Damage: +8%>` | 1H Primary | Pedang mithril bercahaya redup dengan ayunan sangat gesit. |
| **T5** | **10** | **Adamantite Sword** | `ATK +118` | `<STR: +12>`, `<VIT: +6>`, `<Critical Damage: +12%>` | 1H Primary | Bilah logam adamantite legendaris yang tak dapat tergores. |


## 🗡️ Tipe 03. Gloves

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **11** | **Leather Knuckles** | `ATK +18` | `<STR: +1>`, `<AGI: +1>` | 1H Primary; SP Regen +1% | Sarung tinju kulit berlapis besi sederhana praktisi bela diri. |
| **T2** | **12** | **Steel Knuckles** | `ATK +30` | `<STR: +2>`, `<AGI: +3>` | 1H Primary; SP Regen +2% | Tinju baja bergigi tumpul untuk memperkeras hantaman tinju. |
| **T3** | **13** | **Silver Claws** | `ATK +48` | `<STR: +4>`, `<AGI: +5>`, `<LUK: +2>`, `<Critical Rate: +5%>` | 1H Primary; Critical Rate +5% | Cakar tempur perak runcing yang menyasar celah vital lawan. |
| **T4** | **14** | **Mithril Claws** | `ATK +72` | `<STR: +7>`, `<AGI: +8>`, `<Critical Damage: +10%>`, `<Action Speed: +3>` | 1H Primary; Action Speed +3 | Cakar mithril aerodinamis untuk pukulan berkecepatan tinggi. |
| **T5** | **15** | **Adamantite Cestus** | `ATK +106` | `<STR: +10>`, `<AGI: +12>`, `<Critical Damage: +15%>`, `<Action Speed: +5>` | 1H Primary; Action Speed +5 | Pelindung tinju adamantite berdaya bentur penghancur batu. |


## 🗡️ Tipe 04. Spear

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **16** | **Iron Spear** | `ATK +20` | `<STR: +1>`, `<DEX: +1>`, `<Armor Penetration: +5%>` | 1H Primary; Armor Piercing +5% | Tombak besi bertangkai kayu dengan daya tusuk stabil. |
| **T2** | **17** | **Steel Lance** | `ATK +34` | `<STR: +3>`, `<DEX: +2>`, `<Armor Penetration: +8%>` | 1H Primary; Armor Piercing +8% | Tombak baja lancip standar barisan penusuk infanteri. |
| **T3** | **18** | **Silver Halberd** | `ATK +54` | `<STR: +5>`, `<DEX: +4>`, `<Armor Penetration: +12%>` | 1H Primary; Armor Piercing +12% | Tombak berbilah kapak perak untuk menusuk sekaligus menebas. |
| **T4** | **19** | **Mithril Spear** | `ATK +78` | `<STR: +8>`, `<DEX: +6>`, `<Critical Damage: +8%>`, `<Armor Penetration: +15%>` | 1H Primary; Armor Piercing +15% | Tombak ringan berujung mithril yang mampu menembus pelat tebal. |
| **T5** | **20** | **Adamantite Lance** | `ATK +112` | `<STR: +12>`, `<DEX: +9>`, `<Critical Damage: +12%>`, `<Armor Penetration: +20%>` | 1H Primary; Armor Piercing +20% | Tombak kavaleri terkeras pemecah formasi pertahanan musuh. |


## 🗡️ Tipe 05. Axe

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **21** | **Iron Axe** | `ATK +26` | `<STR: +2>`, `<Critical Damage: +5%>` | 1H Primary; Critical Damage +5% | Kapak besi bergagang kayu dengan momentum ayunan berat. |
| **T2** | **22** | **Steel War Axe** | `ATK +42` | `<STR: +5>`, `<Critical Damage: +10%>` | 1H Primary; Critical Damage +10% | Kapak perang baja dengan mata pisau tebal pemecah tameng. |
| **T3** | **23** | **Silver Cleaver** | `ATK +64` | `<STR: +8>`, `<LUK: +2>`, `<Critical Damage: +15%>` | 1H Primary; Critical Damage +15% | Kapak perak tajam dengan potensi hantaman kritikal tinggi. |
| **T4** | **24** | **Mithril Battleaxe** | `ATK +92` | `<STR: +12>`, `<Critical Damage: +20%>` | 1H Primary; Stun Chance 15% | Kapak perang mithril berbobot pas untuk ayunan mematikan. |
| **T5** | **25** | **Adamantite Executioner** | `ATK +132` | `<STR: +18>`, `<Critical Damage: +30%>` | 1H Primary; Stun Chance 25% | Kapak algojo raksasa pemenggal zirah paling tebal di Nusvanir. |


## 🗡️ Tipe 06. Staff

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **26** | **Pine Staff** | `MAT +18` | `<INT: +2>`, `<Max MP: +10>`, `<MRG Plus: +0.5%>` | 1H Primary; MP Regen +0.5% | Tongkat sihir kayu pinus sederhana pemandu aliran Mana. |
| **T2** | **27** | **Oak Staff** | `MAT +32` | `<INT: +4>`, `<Max MP: +20>`, `<MRG Plus: +1.0%>` | 1H Primary; MP Regen +1.0% | Tongkat kayu ek padat yang memperkuat fokus mantra dasar. |
| **T3** | **28** | **Hardwood Staff** | `MAT +50` | `<INT: +7>`, `<Max MP: +35>`, `<MDF: +4>`, `<MRG Plus: +1.5%>` | 1H Primary; MP Regen +1.5% | Tongkat jati purba berenergi alam yang menstabilkan Mana. |
| **T4** | **29** | **Spiritwood Staff** | `MAT +74` | `<INT: +11>`, `<Max MP: +55>`, `<MDF: +8>` | 1H Primary; MP Cost -10% | Tongkat kayu arwah Aksuara yang menghemat konsumsi energi sihir. |
| **T5** | **30** | **Elderwood Staff** | `MAT +108` | `<INT: +16>`, `<Max MP: +80>`, `<MDF: +12>` | 1H Primary; MP Cost -15% | Tongkat kayu purba Maharuha penyalur sihir tingkat tinggi. |


## 🗡️ Tipe 07. Rune

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **31** | **Mana Rune** | `MAT +18` | `<INT: +2>`, `<Max MP: +15>`, `<MRG Plus: +0.5%>` | Neutral/Arcane; MP Regen +0.5% | Batu rune kristal bening penyerap energi Mana murni. |
| **T2** | **32** | **Fire Rune** | `MAT +34` | `<INT: +4>`, `<STR: +2>` | Fire Element; Burn Rate +20% | Batu rune merah menyala penyalur kobaran sihir api. |
| **T2** | **33** | **Water Rune** | `MAT +34` | `<INT: +4>`, `<VIT: +2>` | Water Element; Healing +15% | Batu rune biru jernih pengalir sihir air dan pemulihan. |
| **T2** | **34** | **Earth Rune** | `MAT +34` | `<INT: +4>`, `<DEF: +6>` | Earth Element; Stun Rate +15% | Batu rune cokelat padat pemanggil keteguhan daya bumi. |
| **T2** | **35** | **Wind Rune** | `MAT +34` | `<INT: +4>`, `<AGI: +3>` | Wind Element; Action Speed +2 | Batu rune hijau zamrud pemanggil pusaran angin cepat. |
| **T3** | **36** | **Thunder Rune** | `MAT +54` | `<INT: +7>`, `<DEX: +3>` | Electric Element; Paralyze +20% | Batu rune kuning percikan petir pelumpuh saraf musuh. |
| **T3** | **37** | **Ice Rune** | `MAT +54` | `<INT: +7>`, `<LUK: +3>` | Ice Element; Freeze/Slow +20% | Batu rune es glasial pembeku gerakan dan aliran darah. |
| **T3** | **38** | **Steel Rune** | `MAT +54` | `<INT: +7>`, `<VIT: +4>`, `<Armor Penetration: +15%>` | Steel Element; Armor Piercing +15% | Batu rune logam keras penghantar getaran penembus zirah. |
| **T3** | **39** | **Echo Rune** | `MAT +54` | `<INT: +7>`, `<LUK: +4>` | Sound Element; Silence Rate +25% | Batu rune resonansi suara pembungkam mantra penyihir. |
| **T4** | **40** | **Light Rune** | `MAT +82` | `<INT: +11>`, `<LUK: +5>`, `<Element Amplify Holy: +30%>` | Holy Element; Anti-Undead +30% | Batu rune cahaya suci pemusnah iblis dan kutukan gelap. |
| **T4** | **41** | **Dark Rune** | `MAT +82` | `<INT: +11>`, `<LUK: +5>`, `<Element Amplify Dark: +30%>` | Dark Element; Curse/Poison +30% | Batu rune obsidian gelap penabur kutukan pengerat sukma. |
| **T5** | **42** | **Void Rune** | `MAT +122` | `<INT: +16>`, `<LUK: +8>`, `<True Damage Boost: +20%>` | Void Element; True Damage / Def Ignore | Batu rune kehampaan kosmik penghancur batas pertahanan. |


## 🗡️ Tipe 08. Long Bow (2H)

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **43** | **Pine Longbow** | `ATK +22` | `<DEX: +2>`, `<Ranged>`, `<Hit Rate: +3%>` | 2H; <Ranged>; Hit Rate +3% | Busur panjang kayu pinus lentur standar pemburu pemula. |
| **T2** | **44** | **Oak Longbow** | `ATK +36` | `<DEX: +4>`, `<LUK: +1>`, `<Ranged>`, `<Hit Rate: +5%>` | 2H; <Ranged>; Hit Rate +5% | Busur kayu ek dengan tarikan tali kencang dan akurat. |
| **T3** | **45** | **Hardwood Longbow** | `ATK +56` | `<DEX: +7>`, `<LUK: +2>`, `<Ranged>`, `<Critical Rate: +5%>` | 2H; <Ranged>; Critical Rate +5% | Busur jati berdaya pegas tinggi pembidik titik mematikan. |
| **T4** | **46** | **Spiritwood Bow** | `ATK +82` | `<DEX: +11>`, `<Critical Damage: +10%>`, `<Ranged>`, `<Critical Rate: +8%>` | 2H; <Ranged>; Critical Rate +8% | Busur kayu arwah yang melesatkan anak panah berkecepatan angin. |
| **T5** | **47** | **Elderwood Greatbow** | `ATK +118` | `<DEX: +16>`, `<Critical Damage: +15%>`, `<Ranged>`, `<Critical Rate: +12%>` | 2H; <Ranged>; Critical Rate +12% | Busur agung purba penembus benteng dari jarak sangat jauh. |


## 🗡️ Tipe 09. Crossbow

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **48** | **Iron Crossbow** | `ATK +24` | `<DEX: +1>`, `<STR: +1>`, `<Ranged>`, `<Armor Penetration: +5%>` | 1H Primary; <Ranged>; Armor Piercing +5% | Busur silang mekanis besi berpicu pegas sederhana. |
| **T2** | **49** | **Steel Repeater** | `ATK +40` | `<DEX: +3>`, `<STR: +2>`, `<Ranged>`, `<Armor Penetration: +8%>` | 1H Primary; <Ranged>; Armor Piercing +8% | Busur silang baja berkecepatan kokang dan tembak stabil. |
| **T3** | **50** | **Silver Arbalest** | `ATK +60` | `<DEX: +5>`, `<STR: +3>`, `<Ranged>`, `<Armor Penetration: +12%>` | 1H Primary; <Ranged>; Armor Piercing +12% | Arbalest perak bertekanan tinggi penembus tameng tebal. |
| **T4** | **51** | **Mithril Repeater** | `ATK +88` | `<DEX: +8>`, `<STR: +5>`, `<Ranged>`, `<Armor Penetration: +16%>` | 1H Primary; <Ranged>; Armor Piercing +16% | Busur mekanis mithril berbobot ringan untuk berondongan baut. |
| **T5** | **52** | **Adamantite Arbalest** | `ATK +126` | `<DEX: +12>`, `<STR: +7>`, `<Ranged>`, `<Armor Penetration: +20%>` | 1H Primary; <Ranged>; Armor Piercing +20% | Mesin pelontar baut adamantite pemecah zirah baja berat. |


## 🗡️ Tipe 10. Dagger

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **53** | **Iron Dagger** | `ATK +16` | `<DEX: +1>`, `<AGI: +1>`, `<Finesse>`, `<Action Speed: +2>` | 1H Primary; <Finesse>; Action Speed +2 | Belati besi kecil yang sangat lincah untuk tikaman kilat. |
| **T2** | **54** | **Steel Dagger** | `ATK +28` | `<DEX: +3>`, `<AGI: +2>`, `<Finesse>`, `<Critical Rate: +4%>` | 1H Primary; <Finesse>; Critical Rate +4% | Belati baja bermata ganda yang disukai para pencuri dan pengintai. |
| **T3** | **55** | **Silver Stiletto** | `ATK +44` | `<DEX: +5>`, `<AGI: +4>`, `<LUK: +2>`, `<Finesse>`, `<Critical Rate: +7%>` | 1H Primary; <Finesse>; Critical Rate +7% | Belati stiletto ramping penembus celah sambungan baju zirah. |
| **T4** | **56** | **Mithril Dirk** | `ATK +66` | `<DEX: +8>`, `<AGI: +6>`, `<Critical Damage: +10%>`, `<Finesse>`, `<Action Speed: +4>` | 1H Primary; <Finesse>; Action Speed +4 | Belati mithril tanpa bobot pemasti serangan kritikal dari balik bayang. |
| **T5** | **57** | **Adamantite Kris** | `ATK +96` | `<DEX: +12>`, `<AGI: +9>`, `<Critical Damage: +15%>`, `<Finesse>`, `<Critical Rate: +12%>` | 1H Primary; <Finesse>; Critical Rate +12% | Keris berlekuk adamantite legendaris penyobek daging lawan. |


---

# BAGIAN II: SENJATA KHUSUS FAKSI & WILAYAH (REGIONAL & FACTION SETS)

| Tier | ID | Nama Senjata | Stat Utama | Base Stat Notetags | Efek & Traits | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **T1** | **58** | **Mandalagiri Broadsword** | `ATK +24` | `<STR: +2>`, `<NUSV Set: Mandalagiri>` | 1H; Set Mandalagiri (1/5) | Pedang tebas lebar senjata resmi pasukan infanteri Mandalagiri. |
| **T1** | **59** | **Mandalagiri Halberd** | `ATK +22` | `<STR: +1>`, `<DEX: +1>`, `<Armor Penetration: +5%>`, `<NUSV Set: Mandalagiri>` | 1H; Set Mandalagiri (1/5); Piercing +5% | Tombak berkapak penjaga jarak lawan dalam barisan tombak. |
| **T2** | **60** | **Loka Cakra Focus Staff** | `MAT +35` | `<INT: +5>`, `<Max MP: +25>`, `<NUSV Set: Loka Cakra>` | 1H; Set Loka Cakra (1/4) | Tongkat media ciptaan Cassian pengonversi hayat menjadi Mana. |
| **T2** | **61** | **Loka Cakra Arcane Rune** | `MAT +36` | `<INT: +5>`, `<LUK: +2>`, `<NUSV Set: Loka Cakra>` | 1H; Set Loka Cakra (1/4) | Batu rune buatan dengan sirkuit energi manipulasi medan gaya. |
| **T2** | **62** | **Outcast Curved Scimitar** | `ATK +38` | `<DEX: +3>`, `<AGI: +2>`, `<Finesse>`, `<NUSV Set: Cakrawala Outcast>` | 1H; <Finesse>; Set Cakrawala (1/4) | Pedang lengkung pembegal gurun pembuka luka pendarahan. |
| **T2** | **63** | **Desert Viper Dagger** | `ATK +30` | `<DEX: +4>`, `<AGI: +3>`, `<Finesse>`, `<NUSV Set: Cakrawala Outcast>` | 1H; <Finesse>; Set Cakrawala (1/4) | Belati bertakik racun bisa ular gurun pembunuh senyap. |
| **T2** | **64** | **Outcast Hand Crossbow** | `ATK +40` | `<DEX: +4>`, `<STR: +2>`, `<Ranged>`, `<Action Speed: +2>`, `<NUSV Set: Cakrawala Outcast>` | 1H; <Ranged>; Set Cakrawala (1/4) | Busur silang satu tangan favorit perampok oasis dari kejauhan. |
| **T3** | **65** | **Sylvana Aksuara Bow** | `ATK +58` | `<DEX: +8>`, `<LUK: +3>`, `<Ranged>`, `<Critical Rate: +8%>`, `<NUSV Set: Sylvana>` | 2H; <Ranged>; Set Sylvana (1/4) | Busur hidup yang ditumbuhkan langsung dari akar suci Aksuara. |
| **T3** | **66** | **Sylvana Silver Rapier** | `ATK +54` | `<DEX: +6>`, `<AGI: +4>`, `<Finesse>`, `<Action Speed: +2>`, `<NUSV Set: Sylvana>` | 1H; <Finesse>; Set Sylvana (1/4) | Pedang tusuk perak ramping penari pedang penjaga Maharuna. |
| **T3** | **67** | **Sylvana Fan Dagger** | `ATK +46` | `<DEX: +5>`, `<AGI: +6>`, `<Finesse>`, `<NUSV Set: Sylvana>` | 1H; <Finesse>; Set Sylvana (1/4) | Kipas belati berbilah tajam penepis tebasan dari arah tak terduga. |
| **T3** | **68** | **Brahma-Kera Cliffstaff** | `ATK +50` | `<STR: +6>`, `<AGI: +4>`, `<NUSV Set: Brahma-Kera>` | 1H; Set Brahma-Kera (1/4) | Tongkat kayu ulin Kiskendha Giri berdaya pukul pematah tulang. |
| **T3** | **69** | **Brahma-Kera Stone Fists** | `ATK +52` | `<STR: +6>`, `<DEX: +4>`, `<NUSV Set: Brahma-Kera>` | 1H; Set Brahma-Kera (1/4) | Cakar batu ukir prasasti purba senjata bela diri mematikan kera wira. |
| **T3** | **70** | **Agnigarba Magma Cleaver** | `ATK +66` | `<STR: +9>`, `<Max SP: +15>`, `<Critical Damage: +15%>`, `<NUSV Set: Agnigarba>` | 1H; Fire Element; Set Agnigarba (1/5) | Kapak tebas bersuhu membara pembelah batu dan tengkorak. |
| **T3** | **71** | **Grok Ironbone Greatblade** | `ATK +76` | `<STR: +11>`, `<VIT: +4>`, `<Action Speed: -4>`, `<NUSV Set: Agnigarba>` | 2H; Set Agnigarba (1/5) | Pedang raksasa campuran tulang monster dan besi hitam sang kepala suku. |
| **T3** | **72** | **Agnigarba Horn Spear** | `ATK +56` | `<STR: +7>`, `<DEX: +4>`, `<Armor Penetration: +15%>`, `<NUSV Set: Agnigarba>` | 1H; Set Agnigarba (1/5) | Tombak pemburu puncak gunung berujung tanduk Arkananta purba. |
| **T4** | **73** | **Biksu Cahaya Prayer Beads** | `ATK +70` | `<STR: +7>`, `<INT: +7>`, `<NUSV Set: Biksu Cahaya>` | 1H; Holy Element; Set Biksu Cahaya (1/4) | Tasbih kayu cendana berselubung sihir penyucian hantaman tangan kosong. |
| **T4** | **74** | **Padusan Cleansing Staff** | `MAT +78` | `<INT: +12>`, `<VIT: +5>`, `<MDF: +20>`, `<NUSV Set: Biksu Cahaya>` | 1H; Water/Holy; Set Biksu Cahaya (1/4) | Tongkat kayu ziarah pemancar energi suci pembersih racun sekutu. |
| **T4** | **75** | **Jatayu Aerial Lance** | `ATK +82` | `<DEX: +9>`, `<AGI: +8>`, `<Action Speed: +5>`, `<NUSV Set: Sayap Garuda>` | 1H; Wind Element; Set Sayap Garuda (1/5) | Tombak ksatria langit penusuk kilat dari ketinggian angkasa. |
| **T4** | **76** | **Garuda Stormwind Bow** | `ATK +86` | `<DEX: +12>`, `<AGI: +7>`, `<Ranged>`, `<Hit Rate: +15%>`, `<NUSV Set: Sayap Garuda>` | 2H; <Ranged>; Set Sayap Garuda (1/5) | Busur sayap emas pelepas anak panah badai tanpa pernah meleset. |
| **T4** | **77** | **Garuda Golden Talons** | `ATK +74` | `<STR: +7>`, `<AGI: +10>`, `<NUSV Set: Sayap Garuda>` | 1H; Set Sayap Garuda (1/5) | Cakar logam emas pencabik sayap dan tameng pasukan musuh. |
| **T5** | **78** | **Dawn Greatblade** | `ATK +152` | `<STR: +16>`, `<VIT: +8>`, `<Critical Damage: +20%>`, `<NUSV Set: Senopati Prabha>` | 2H; Holy Element; Set Senopati Prabha (1/5) | Pedang tebas fajar suci penebas legiun iblis Raksamala. |
| **T5** | **79** | **Sunlit Solarius Sword** | `ATK +120` | `<STR: +12>`, `<INT: +8>`, `<NUSV Set: Senopati Prabha>` | 1H; Holy Element; Set Senopati Prabha (1/5) | Pedang kesatria matahari pengikis tabir kegelapan dan kutukan. |
| **T5** | **80** | **Staff of Prabha Suci** | `MAT +115` | `<INT: +18>`, `<Max MP: +100>`, `<MDF: +35>`, `<Element Amplify Holy: +25%>`, `<NUSV Set: Prabha Suci>` | 1H; Holy Element; Set Prabha Suci (1/4) | Tongkat pusaka akademi pemanggil keajaiban pemulihan tanpa tanding. |
| **T5** | **81** | **Avesari Holy Rune** | `MAT +120` | `<INT: +18>`, `<LUK: +10>`, `<NUSV Set: Prabha Suci>` | 1H; Holy Element; Set Prabha Suci (1/4) | Batu rune suci tertua pemancar cahaya fajar pemusnah kegelapan. |
| **T5** | **82** | **Drahkthar Bloodblade** | `ATK +125` | `<STR: +14>`, `<LUK: +8>`, `<NUSV Set: Drahkthar>` | 1H; Dark Element; Set Drahkthar (1/5) | Bilah pedang terkutuk haus darah pemulih luka raga sang pemilik. |
| **T5** | **83** | **Sangrahal Executioner** | `ATK +138` | `<STR: +18>`, `<Critical Damage: +25%>`, `<NUSV Set: Drahkthar>` | 1H; Dark Element; Set Drahkthar (1/5) | Kapak algojo sang raja iblis pemenggal musuh yang sekarat. |
| **T5** | **84** | **Drahkthar Sin Rune** | `MAT +122` | `<INT: +18>`, `<LUK: +12>`, `<NUSV Set: Drahkthar>` | 1H; Dark Element; Set Drahkthar (1/5) | Batu rune 7 dosa penghisap darah caster demi ledakan sihir neraka. |
| **T5** | **85** | **Uru Mirror Staff** | `MAT +112` | `<INT: +18>`, `<LUK: +10>`, `<MDF: +40>`, `<NUSV Set: Ilusi Uru>` | 1H; Magic Reflection 20%; Set Ilusi Uru (1/3) | Tongkat cermin purba pemantul kembali serangan sihir ke pengirimnya. |
| **T5** | **86** | **Thalantira Void Rune** | `MAT +124` | `<INT: +20>`, `<LUK: +12>`, `<True Damage Boost: +25%>`, `<NUSV Set: Ilusi Uru>` | 1H; True Damage; Set Ilusi Uru (1/3) | Batu rune jurang Void penembus segala ilusi dan tameng pertahanan. |


---

# BAGIAN III: SENJATA PUNCAK (DEDICATED TIER APEX / MYTHIC WEAPONS)

| Tier | ID | Nama Senjata Apex | Stat Utama | Base Stat Notetags | Efek Puncak & Keunikan | Deskripsi In-Game |
| :---: | :---: | :---| :---: | :---| :---| :---|
| **APEX** | **87** | **Agnivara, Sunforged Greatblade** | `ATK +210` | `<STR: +24>`, `<VIT: +8>`, `<Max SP: +60>`, `<Critical Damage: +25%>` | 2H; Fire Element; Solar Flare Ignition | Pedang matahari purba berbilah kobaran surya pencipta semesta. |
| **APEX** | **88** | **Avespati, Blade of First Dawn** | `ATK +168` | `<STR: +18>`, `<INT: +10>`, `<VIT: +8>`, `<Critical Damage: +20%>` | 1H; Holy Element; Pure Light Cleansing | Bilah suci fajar pertama anugerah pelindung tertinggi Avalerion. |
| **APEX** | **89** | **Vajra Asura Fists** | `ATK +152` | `<STR: +16>`, `<AGI: +18>`, `<Max SP: +35>`, `<Critical Damage: +25%>` | 1H; Thunder Element; Asura Barrage +2 Hits | Senjata tinju petir dewata pencipta berondongan pukulan asura. |
| **APEX** | **90** | **Gungnir of the Sky Realm** | `ATK +160` | `<STR: +18>`, `<DEX: +14>`, `<Critical Damage: +20%>`, `<Hit Rate: +100%>` | 1H; Unavoidable Strike (Hit Rate 100%) | Tombak angkasa pembidik takdir yang mustahil luput dari sasaran. |
| **APEX** | **91** | **Raksasa Bloodcleaver** | `ATK +188` | `<STR: +26>`, `<Max HP: +100>`, `<Critical Damage: +40%>` | 1H; Dark Element; Life Leech 15% | Kapak haus darah raksasa penelan jiwa setiap makhluk yang ditebasnya. |
| **APEX** | **92** | **Maharuha World Branch** | `MAT +156` | `<INT: +24>`, `<VIT: +10>`, `<Max MP: +150>`, `<Element Amplify All: +25%>` | 1H; All Elemental Damage +25% | Cabang suci Pohon Dunia Maharuha penyatu seluruh elemen kehidupan. |
| **APEX** | **93** | **Time Rune** | `MAT +175` | `<INT: +24>`, `<AGI: +12>`, `<LUK: +12>`, `<Signature: Chronos Control>` | 1H; Chronos Control (Manipulasi Waktu & Giliran) | Artefak sang waktu Kala Laksana pengendali aliran masa lalu dan depan. |
| **APEX** | **94** | **Garuda Sky Piercer** | `ATK +168` | `<DEX: +24>`, `<AGI: +10>`, `<Critical Damage: +25%>`, `<Ranged>`, `<Armor Penetration: +35%>` | 2H; Wind Element; <Ranged>; Armor Piercing +35% | Busur dewa elang kencana pelontar panah penembus cakrawala langit. |
| **APEX** | **95** | **Volley of Retribution** | `ATK +178` | `<DEX: +18>`, `<STR: +10>`, `<Max SP: +30>`, `<Ranged>` | 1H; <Ranged>; Multi-Shot Volley | Busur silang pembalasan dewa penabur badai baut kehancuran. |
| **APEX** | **96** | **Shadow Fang of Kala** | `ATK +142` | `<DEX: +18>`, `<AGI: +14>`, `<Critical Damage: +30%>`, `<Finesse>` | 1H; <Finesse>; Instant Kill 5% | Taring bayangan sang waktu pemutus benang kehidupan seketika. |

