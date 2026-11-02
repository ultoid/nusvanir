# ⚔️ Master Kompendium Kelas, Jurus & Kitab Pusaka Nusvanir
> **Dokumentasi Lengkap Sistem Kelas (50 Kelas), Jurus Tempur (5 Pilar), Gulungan Ilmu (Scroll), dan Kitab Pusaka (Grimoire).**

---

## 🧭 1. Arsitektur Inti Sistem Perkembangan Karakter

Dunia Nusvanir menerapkan perpaduan sistem Turn-Based RPG modern dengan pemisahan tegas antara pertumbuhan karakter dan penguasaan profesi:

### A. Sistem Dual-Leveling (Level Dasar vs Job Level)
* **Level Karakter / Base Level (Lv 1 – 99):**
  * Tidak pernah berkurang atau reset saat promosi / berpindah kelas.
  * Merupakan penentu kapasitas dasar ketahanan hidup karakter.
  * Memberikan **Poin Alokasi Bebas (Free Stat Points)** setiap naik level untuk didistribusikan pemain ke 6 Base Stats (`STR, INT, DEX, LUK, AGI, VIT`).
* **Level Kelas / Job Level (Lv 1 – Max Tier Cap):**
  * Setiap kelas memiliki batas level maksimum sesuai tier (`Tier 1: Lv 10`, `Tier 2: Lv 30`, `Tier 3: Lv 40`, `Tier 4: Lv 50`, `Tier 5: Lv 60`, `Tier 6: Lv 70`).
  * Setiap berganti ke kelas baru, Job Level dimulai dari Lv 1, namun riwayat penguasaan kelas lama **tetap tersimpan** di memori sistem (tidak hilang).
  * Memberikan **Pertumbuhan Stat Alami (Fixed Stat Growth)** permanen yang memperkuat arketipe kelas tersebut.

### B. Retensi Jurus Lintas Profesi (Cross-Class Skill Mastery)
* Seluruh jurus yang telah dipelajari oleh karakter (baik dari pencapaian Job Level maupun dipelajari melalui **Scroll**) **tetap dikuasai secara permanen** saat karakter berpindah kelas.
* Pemain dapat meracik kombinasi strategi hibrida antar kelas (misal: Warrior yang mempelajari jurus pelindung dari Squire atau penyembuhan dasar dari Acolyte).

### C. 5 Pilar Jurus Tempur (Combat Skill Pillars)
Seluruh movepool kelas dirancang simetris berdasarkan 5 pilar taktis:
1. 💥 **Pillar 1: Single Target Finisher** — Serangan fokus tunggal dengan pengali damage tinggi untuk menumbangkan target prioritas.
2. 🛡️ **Pillar 2: Utility / Buff / Stance** — Penguatan stat ofensif/defensif, provokasi (Taunt), atau postur taktis tim.
3. 🌊 **Pillar 3: Multi-Target AoE** — Serangan sapuan area untuk membersihkan gelombang musuh.
4. ⚡ **Pillar 4: Breaker / Status Infliction** — Pengikis pertahanan (`Vulnerable`), interupsi (`Stun`), maupun infeksi status (`Bleed, Burn, Freeze, Poison`).
5. 🌟 **Pillar 5: Jurus Pamungkas (Ultimate)** — Jurus pamungkas berskala destruktif tinggi dengan biaya SP/MP besar. **Eksklusif hanya dapat dikuasai melalui promosi kelas dan tidak dapat dipelajari via Scroll.**

### D. Gulungan Ilmu (Scroll) vs Kitab Pusaka (Grimoire)
| Kategori | Tipe Item | Sifat Penggunaan | Fungsi & Mekanisme | Contoh & Penerapan |
| :--- | :---: | :---: | :--- | :--- |
| **📜 Gulungan Ilmu (Scroll)** | `Regular Item` | **Habis Pakai (Consumable)** | Mengajarkan satu jurus tempur tertentu secara permanen kepada karakter yang kompatibel. Setelah dipelajari, gulungan ilmu akan musnah/hilang dari inventori. | *Scroll: Power Strike, Scroll: Heavy Impact, Scroll: Flame Burst* (Total 182 Scroll) |
| **📖 Kitab Pusaka (Grimoire)** | `Key Item` | **Permanen (Non-Consumable)** | Membuka mantra utilitas lapangan / penjelajahan dunia luar battle. Kitab pusaka tetap berada di tas pemain selamanya dan tidak pernah hilang saat digunakan. | *Grimoire: Lumos, Grimoire: Garuda's Wings, Grimoire: Trailblaze, Grimoire: Water Strider* (4 Kitab Utama) |

### E. Sihir Putih (White Magic) di Luar Pertempuran
* Seluruh mantra **White Magic** (pemulihan HP dan penyembuhan status abnormal seperti *Healing Light, Medica Wave, Purify*) berstatus `occasion: 0` (Selalu Aktif).
* Karakter dapat melancarkannya dari menu lapangan di luar pertarungan tanpa harus memasuki battle, memberikan sustain tinggi bagi petualang.

### F. Sistem Pasif & Karakteristik Kelas
* Skill pasif berjalan otomatis melalui engine `YEP_AutoPassiveStates` berdasarkan kondisi trait kelas.
* Setiap kelas memiliki kemahiran senjata (`Weapon Types`) dan pelindung (`Armor Types`) khusus yang menentukan efisiensi tempur.

---

## 📖 2. Kitab Pusaka Grimoire (Utilitas Lapangan & Penjelajahan Dunia)

Kitab Grimoire adalah pusaka purba langka yang memberikan kemampuan sihir di luar pertempuran untuk mengatasi rintangan dunia Nusvanir:

| Skill ID | Nama Mantra | Item ID | Nama Kitab Pusaka | Tipe / Biaya | Akses Menu | Efek Lapangan (World Map & Dungeon) |
| :---: | :--- | :---: | :--- | :---: | :---: | :--- |
| `#560` | **Lumos** | `#582` | `Grimoire: Lumos` | `White Magic` / `5 MP` | Selalu (`occasion: 0`) | Memancarkan bola cahaya suci yang menerangi kegelapan gua, dungeon tanpa obor, dan mengusir kabut malam pekat. |
| `#561` | **Garuda's Wings** | `#583` | `Grimoire: Garuda's Wings` | `Skill` / `10 MP` | Menu Saja (`occasion: 2`) | Memanggil sayap spiritual Garuda untuk melakukan **Fast Travel** seketika menuju kota, pos perkemahan, atau landmark yang telah dikunjungi sebelumnya. |
| `#562` | **Trailblaze** | `#584` | `Grimoire: Trailblaze` | `Skill` / `10 SP` | Selalu (`occasion: 0`) | Menyalurkan kekuatan tebasan pemecah untuk **menyingkirkan rintangan** fisik seperti batu besar, reruntuhan jalan, semak berduri, atau gerbang yang rapuh. |
| `#563` | **Water Strider** | `#585` | `Grimoire: Water Strider` | `White Magic` / `10 MP` | Menu Saja (`occasion: 2`) | Membentuk pijakan aether di bawah kaki, memungkinkan karakter **berjalan melintasi permukaan air** di dalam dungeon berdanau atau kanal bawah tanah. |

---

## 🌳 3. Bagan Lengkap Pohon Evolusi 50 Kelas Nusvanir

```mermaid
graph TD
    %% Jalur Fisik
    subgraph Jalur_Fisik [🛡️ Jalur Fisik - Melee / Tank / Bela Diri]
        T1_Fighter["Fighter (T1 - Lv 10)"] --> T2_Warrior["Warrior (T2 - Lv 30)"]
        T1_Fighter --> T2_Squire["Squire (T2 - Lv 30)"]
        T1_Fighter --> T2_Brawler["Brawler (T2 - Lv 30)"]
        T2_Warrior --> T3_Mercenary["Mercenary (T3 - Lv 40)"]
        T2_Squire --> T3_Knight["Knight (T3 - Lv 40)"]
        T2_Brawler --> T3_MartialArtist["Martial Artist (T3 - Lv 40)"]
        T3_Mercenary --> T4_Champion["Champion (T4 - Lv 50)"]
        T3_Knight --> T4_Dragoon["Dragoon (T4 - Lv 50)"]
        T3_Knight --> T4_Paladin["Paladin (T4 - Lv 50)"]
        T3_MartialArtist --> T4_Monk["Monk (T4 - Lv 50)"]
        T4_Champion --> T5_Berserker["Berserker (T5 - Lv 60)"]
        T4_Dragoon --> T5_SkySovereign["Sky Sovereign (T5 - Lv 60)"]
        T4_Paladin --> T5_DeathKnight["Death Knight (T5 - Lv 60)"]
        T4_Paladin --> T5_HolyKnight["Holy Knight (T5 - Lv 60)"]
        T4_Monk --> T5_Brahma["Brahma (T5 - Lv 60)"]
    end

    %% Jalur Sihir
    subgraph Jalur_Sihir [🔮 Jalur Sihir - Arcane / Elemen / Suci / Gelap]
        T1_Apprentice["Apprentice (T1 - Lv 10)"] --> T2_Magician["Magician (T2 - Lv 30)"]
        T1_Apprentice --> T2_Acolyte["Acolyte (T2 - Lv 30)"]
        T1_Apprentice --> T2_Occultist["Occultist (T2 - Lv 30)"]
        T2_Magician --> T3_Mage["Mage (T3 - Lv 40)"]
        T2_Acolyte --> T3_Cleric["Cleric (T3 - Lv 40)"]
        T2_Occultist --> T3_Cultist["Cultist (T3 - Lv 40)"]
        T3_Mage --> T4_Pyromancer["Pyromancer (T4)"]
        T3_Mage --> T4_Hydromancer["Hydromancer (T4)"]
        T3_Mage --> T4_Geomancer["Geomancer (T4)"]
        T3_Mage --> T4_Aeromancer["Aeromancer (T4)"]
        T3_Mage --> T4_Electromancer["Electromancer (T4)"]
        T3_Mage --> T4_Cryomancer["Cryomancer (T4)"]
        T3_Mage --> T4_Ferromancer["Ferromancer (T4)"]
        T3_Mage --> T4_Echomancer["Echomancer (T4)"]
        T3_Mage --> T5_Archmage["Archmage (T5 - Lv 60)"]
        T3_Mage --> T5_DragonAspect["Dragon Aspect (T5 - Lv 60)"]
        T3_Cleric --> T4_Priest["Priest (T4 - Lv 50)"]
        T3_Cleric --> T5_Shaman["Shaman (T5 - Lv 60)"]
        T3_Cultist --> T4_Necromancer["Necromancer (T4 - Lv 50)"]
        T4_Priest --> T5_HighPriest["High Priest (T5 - Lv 60)"]
        T4_Necromancer --> T5_Warlock["Warlock (T5 - Lv 60)"]
        T5_Archmage --> T6_Chronomancer["Chronomancer (T6 - Lv 70)"]
        T5_Warlock --> T6_VoidIncarnate["Void Incarnate (T6 - Lv 70)"]
    end

    %% Jalur Lincah
    subgraph Jalur_Lincah [🏹 Jalur Lincah - Ranged / Assassin / Speed]
        T1_Scout["Scout (T1 - Lv 10)"] --> T2_Archer["Archer (T2 - Lv 30)"]
        T1_Scout --> T2_Thief["Thief (T2 - Lv 30)"]
        T2_Archer --> T3_Ranger["Ranger (T3 - Lv 40)"]
        T2_Thief --> T3_Rogue["Rogue (T3 - Lv 40)"]
        T3_Ranger --> T4_Sniper["Sniper (T4 - Lv 50)"]
        T3_Ranger --> T5_Beastmaster["Beastmaster (T5 - Lv 60)"]
        T3_Rogue --> T4_Assassin["Assassin (T4 - Lv 50)"]
        T4_Sniper --> T5_Windrunner["Windrunner (T5 - Lv 60)"]
        T4_Assassin --> T5_ShadowWalker["Shadow Walker (T5 - Lv 60)"]
    end
```

---

## 📊 4. Direktori Master 50 Kelas Petualang Nusvanir

### 🛡️ Cabang Jalur Fisik (16 Kelas)
| Tier | CID | Nama Kelas | Promosi Dari | Promosi Lanjutan | Level Cap | Peran & Karakteristik | Pertumbuhan Stat | Senjata Utama | Tautan Berkas |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **T1** | `#1` | **Fighter** | — | Warrior, Squire, Brawler | Lv. 10 | Petarung Melee Serbaguna | `+0.8 STR, +0.6 VIT` | Sword, Long Sword | [Fighter](01_Jalur_Fisik/01_Fighter.md) |
| **T2** | `#2` | **Warrior** | Fighter | Mercenary | Lv. 30 | Bruiser & Offense Frontliner | `+1.2 STR, +1.0 VIT` | Long Sword, Sword | [Warrior](01_Jalur_Fisik/02_Warrior.md) |
| **T2** | `#3` | **Squire** | Fighter | Knight | Lv. 30 | Shield Tank & Protector | `+1.2 VIT, +0.8 STR` | Sword, Spear | [Squire](01_Jalur_Fisik/03_Squire.md) |
| **T2** | `#4` | **Brawler** | Fighter | Martial Artist | Lv. 30 | Combo Striker & Dodge Fighter | `+1.0 STR, +1.0 AGI` | Gloves, Spear | [Brawler](01_Jalur_Fisik/04_Brawler.md) |
| **T3** | `#5` | **Mercenary** | Warrior | Champion | Lv. 40 | Heavy Aggressive Bruiser | `+1.6 STR, +1.2 VIT` | Long Sword, Axe | [Mercenary](01_Jalur_Fisik/05_Mercenary.md) |
| **T3** | `#6` | **Knight** | Squire | Dragoon, Paladin | Lv. 40 | Fortress Defender & Counter Protector | `+1.6 VIT, +1.2 STR` | Sword | [Knight](01_Jalur_Fisik/06_Knight.md) |
| **T3** | `#7` | **Martial Artist** | Brawler | Monk | Lv. 40 | Chi Master & Fast Evasion Striker | `+1.4 AGI, +1.4 STR` | Gloves, Spear | [Martial Artist](01_Jalur_Fisik/07_Martial_Artist.md) |
| **T4** | `#8` | **Champion** | Mercenary | Berserker | Lv. 50 | Offensive Juggernaut Tank | `+1.8 STR, +1.6 VIT` | Sword, Axe | [Champion](01_Jalur_Fisik/08_Champion.md) |
| **T4** | `#9` | **Dragoon** | Knight | Sky Sovereign | Lv. 50 | Aerial Dragoon & High-Mobility Boss Killer | `+1.8 STR, +1.6 AGI` | Spear | [Dragoon](01_Jalur_Fisik/09_Dragoon.md) |
| **T4** | `#10` | **Paladin** | Knight | Death Knight, Holy Knight | Lv. 50 | Holy Guardian & Defensive Fortress | `+1.8 VIT, +1.4 STR, +1.0 INT` | Sword | [Paladin](01_Jalur_Fisik/10_Paladin.md) |
| **T4** | `#11` | **Monk** | Martial Artist | Brahma | Lv. 50 | Asura Chi Burst & Evasion Master | `+1.8 AGI, +1.6 STR` | Gloves, Spear | [Monk](01_Jalur_Fisik/11_Monk.md) |
| **T5** | `#12` | **Berserker** | Champion | — | Lv. 60 | Rage Berserker & World-Breaker Bruiser | `+2.0 STR, +1.6 VIT` | Axe, Long Sword | [Berserker](01_Jalur_Fisik/12_Berserker.md) |
| **T5** | `#13` | **Death Knight** | Paladin | — | Lv. 60 | Dark Bastion & Soul Siphon Dread Knight | `+2.0 VIT, +1.6 STR, +1.2 INT` | Sword, Long Sword | [Death Knight](01_Jalur_Fisik/13_Death_Knight.md) |
| **T5** | `#14` | **Holy Knight** | Paladin | — | Lv. 60 | Sanctuary Avatar & Immortal Holy Vanguard | `+2.0 VIT, +1.6 INT, +1.4 STR` | Sword | [Holy Knight](01_Jalur_Fisik/14_Holy_Knight.md) |
| **T5** | `#15` | **Brahma** | Monk | — | Lv. 60 | Supreme Chi Incarnate & Meridian Annihilator | `+2.0 AGI, +1.6 STR, +1.2 DEX` | Spear, Gloves | [Brahma](01_Jalur_Fisik/15_Brahma.md) |
| **T5** | `#16` | **Sky Sovereign** | Dragoon | — | Lv. 60 | Sky Conqueror & Celestial Skystrike Sovereign | `+2.0 STR, +1.8 AGI` | Spear | [Sky Sovereign](01_Jalur_Fisik/16_Sky_Sovereign.md) |


### 🔮 Cabang Jalur Sihir (21 Kelas)
| Tier | CID | Nama Kelas | Promosi Dari | Promosi Lanjutan | Level Cap | Peran & Karakteristik | Pertumbuhan Stat | Senjata Utama | Tautan Berkas |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **T1** | `#17` | **Apprentice** | — | Magician, Acolyte, Occultist | Lv. 10 | Inisiat Sihir Arcane Pemula | `+0.8 INT, +0.6 DEX` | Staff, Rune | [Apprentice](02_Jalur_Sihir/01_Apprentice.md) |
| **T2** | `#18` | **Magician** | Apprentice | Mage | Lv. 30 | Multi-Elemental Caster | `+1.2 INT, +0.8 DEX` | Staff, Rune | [Magician](02_Jalur_Sihir/02_Magician.md) |
| **T2** | `#19` | **Acolyte** | Apprentice | Cleric | Lv. 30 | Healer & Holy Blessing Support | `+1.0 INT, +1.0 VIT` | Staff, Rune | [Acolyte](02_Jalur_Sihir/03_Acolyte.md) |
| **T2** | `#20` | **Occultist** | Apprentice | Cultist | Lv. 30 | Dark Hexer & Siphon Caster | `+1.0 INT, +1.0 LUK` | Staff, Rune | [Occultist](02_Jalur_Sihir/04_Occultist.md) |
| **T3** | `#21` | **Mage** | Magician | Elementalist - Pyromancer, Elementalist - Hydromancer, Elementalist - Geomancer, Elementalist - Aeromancer, Elementalist - Electromancer, Elementalist - Cryomancer, Elementalist - Ferromancer, Elementalist - Echomancer, Archmage, Dragon Aspect | Lv. 40 | Master Elemental Specialist | `+1.6 INT, +1.0 DEX` | Staff, Rune | [Mage](02_Jalur_Sihir/05_Mage.md) |
| **T3** | `#22` | **Cleric** | Acolyte | Priest, Shaman | Lv. 40 | Party Sustain & Cleanse Healer | `+1.4 INT, +1.4 VIT` | Staff, Rune | [Cleric](02_Jalur_Sihir/06_Cleric.md) |
| **T3** | `#23` | **Cultist** | Occultist | Necromancer | Lv. 40 | Soul Sacrifice & Minion Summoner | `+1.4 INT, +1.4 LUK` | Staff, Rune | [Cultist](02_Jalur_Sihir/07_Cultist.md) |
| **T4** | `#24` | **Elementalist - Pyromancer** | Mage | — | Lv. 50 | Fire Burst & Burn Specialist | `+1.8 INT, +1.2 DEX` | Staff, Rune | [Elementalist - Pyromancer](02_Jalur_Sihir/10_Elementalist_Pyromancer.md) |
| **T4** | `#25` | **Elementalist - Hydromancer** | Mage | — | Lv. 50 | Water Control & Sustain Caster | `+1.8 INT, +1.4 VIT` | Staff, Rune | [Elementalist - Hydromancer](02_Jalur_Sihir/11_Elementalist_Hydromancer.md) |
| **T4** | `#26` | **Elementalist - Geomancer** | Mage | — | Lv. 50 | Earth Barrier & Fortification Caster | `+1.6 INT, +1.6 VIT` | Staff, Rune | [Elementalist - Geomancer](02_Jalur_Sihir/12_Elementalist_Geomancer.md) |
| **T4** | `#27` | **Elementalist - Aeromancer** | Mage | — | Lv. 50 | Wind Mobility & Swift Gale Caster | `+1.8 INT, +1.6 AGI` | Staff, Rune | [Elementalist - Aeromancer](02_Jalur_Sihir/13_Elementalist_Aeromancer.md) |
| **T4** | `#28` | **Elementalist - Electromancer** | Mage | — | Lv. 50 | Lightning Shock & Voltage Burst Caster | `+1.8 INT, +1.4 DEX` | Staff, Rune | [Elementalist - Electromancer](02_Jalur_Sihir/14_Elementalist_Electromancer.md) |
| **T4** | `#29` | **Elementalist - Cryomancer** | Mage | — | Lv. 50 | Ice Freeze & CC Specialist Caster | `+1.8 INT, +1.4 VIT` | Staff, Rune | [Elementalist - Cryomancer](02_Jalur_Sihir/15_Elementalist_Cryomancer.md) |
| **T4** | `#30` | **Elementalist - Ferromancer** | Mage | — | Lv. 50 | Metal Shard & Armored Battle Caster | `+1.6 INT, +1.6 VIT, +1.2 STR` | Staff, Rune | [Elementalist - Ferromancer](02_Jalur_Sihir/16_Elementalist_Ferromancer.md) |
| **T4** | `#31` | **Elementalist - Echomancer** | Mage | — | Lv. 50 | Sonic Vibration & Silence Disruption Caster | `+1.8 INT, +1.2 DEX, +1.2 AGI` | Staff, Rune | [Elementalist - Echomancer](02_Jalur_Sihir/17_Elementalist_Echomancer.md) |
| **T4** | `#32` | **Priest** | Cleric | High Priest | Lv. 50 | High Priest of Sanctuary & Rebirth Healer | `+1.6 INT, +1.6 VIT, +1.0 LUK` | Staff, Rune | [Priest](02_Jalur_Sihir/08_Priest.md) |
| **T4** | `#33` | **Necromancer** | Cultist | Warlock | Lv. 50 | Undead Commander & Corpse Explosion Necromancer | `+1.8 INT, +1.6 LUK` | Staff, Rune | [Necromancer](02_Jalur_Sihir/09_Necromancer.md) |
| **T5** | `#34` | **Archmage** | Mage | Chronomancer | Lv. 60 | Grand Elemental Archmage & Meteor Cataclysm | `+2.0 INT, +1.4 DEX` | Staff, Rune | [Archmage](02_Jalur_Sihir/18_Archmage.md) |
| **T5** | `#35` | **High Priest** | Priest | — | Lv. 60 | Supreme Miracle & Divine Rebirth High Priest | `+2.0 VIT, +1.8 INT` | Staff, Rune | [High Priest](02_Jalur_Sihir/19_High_Priest.md) |
| **T5** | `#36` | **Warlock** | Necromancer | Void Incarnate | Lv. 60 | Netherworld Void Singularity Warlock | `+2.0 INT, +1.6 LUK` | Staff, Rune | [Warlock](02_Jalur_Sihir/20_Warlock.md) |
| **T5** | `#37` | **Shaman** | Cleric | — | Lv. 60 | Ancestral Totem & Primal Spirit Shaman | `+1.8 INT, +1.6 VIT, +1.4 LUK` | Rune, Staff | [Shaman](02_Jalur_Sihir/21_Shaman.md) |
| **T5** | `#38` | **Dragon Aspect** | Mage | — | Lv. 60 | Primordial Dragon Awakening & Breath Aspect | `+1.8 INT, +1.6 STR, +1.6 VIT` | Staff, Rune | [Dragon Aspect](02_Jalur_Sihir/22_Dragon_Aspect.md) |
| **T6** | `#49` | **Chronomancer** | Archmage | — | Lv. 70 | Time Distortion & Chronos Apocalypse Master | `+2.0 INT, +2.0 AGI, +1.6 DEX` | Staff, Rune | [Chronomancer](02_Jalur_Sihir/23_Chronomancer.md) |
| **T6** | `#50` | **Void Incarnate** | Warlock | — | Lv. 70 | Void Incarnate & Absolute Matter Annihilator | `+2.0 INT, +2.0 LUK, +1.6 VIT` | Rune, Staff | [Void Incarnate](02_Jalur_Sihir/24_Void_Incarnate.md) |


### 🏹 Cabang Jalur Lincah (13 Kelas)
| Tier | CID | Nama Kelas | Promosi Dari | Promosi Lanjutan | Level Cap | Peran & Karakteristik | Pertumbuhan Stat | Senjata Utama | Tautan Berkas |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **T1** | `#39` | **Scout** | — | Archer, Thief | Lv. 10 | Pengintai Alam & Penjelajah Cepat | `+0.8 DEX, +0.8 AGI` | Long Bow, Crossbow | [Scout](03_Jalur_Lincah/01_Scout.md) |
| **T2** | `#40` | **Archer** | Scout | Ranger | Lv. 30 | Precision Long-Range Marksman | `+1.2 DEX, +0.8 AGI` | Long Bow, Crossbow | [Archer](03_Jalur_Lincah/02_Archer.md) |
| **T2** | `#41` | **Thief** | Scout | Rogue | Lv. 30 | Stealth Infiltrator & Resource Stealer | `+1.2 AGI, +0.8 DEX, +0.8 LUK` | Dagger | [Thief](03_Jalur_Lincah/03_Thief.md) |
| **T3** | `#42` | **Ranger** | Archer | Sniper, Beastmaster | Lv. 40 | Wilderness Survival & Trap Specialist | `+1.6 DEX, +1.2 AGI` | Long Bow, Crossbow | [Ranger](03_Jalur_Lincah/04_Ranger.md) |
| **T3** | `#43` | **Rogue** | Thief | Assassin | Lv. 40 | Shadow Bleed & Evasive Dual Striker | `+1.6 AGI, +1.2 DEX, +1.0 LUK` | Dagger | [Rogue](03_Jalur_Lincah/05_Rogue.md) |
| **T4** | `#44` | **Sniper** | Ranger | Windrunner | Lv. 50 | Ballista Sniper & Critical Executioner | `+1.8 DEX, +1.4 AGI, +1.2 LUK` | Long Bow, Crossbow | [Sniper](03_Jalur_Lincah/06_Sniper.md) |
| **T4** | `#45` | **Assassin** | Rogue | Shadow Walker | Lv. 50 | Lethal Shadow & Poison Assassin | `+1.8 AGI, +1.6 DEX, +1.2 LUK` | Dagger | [Assassin](03_Jalur_Lincah/07_Assassin.md) |
| **T5** | `#46` | **Beastmaster** | Ranger | — | Lv. 60 | Behemoth Commander & Primordial Beastmaster | `+1.8 DEX, +1.8 VIT, +1.4 STR` | Long Bow | [Beastmaster](03_Jalur_Lincah/08_Beastmaster.md) |
| **T5** | `#47` | **Shadow Walker** | Assassin | — | Lv. 60 | Thousand Blades & Eclipse Shadow Walker | `+2.0 AGI, +1.6 DEX, +1.4 LUK` | Dagger | [Shadow Walker](03_Jalur_Lincah/09_Shadow_Walker.md) |
| **T5** | `#48` | **Windrunner** | Sniper | — | Lv. 60 | Sonic Tempest & Celestial Windrunner | `+2.0 DEX, +1.8 AGI` | Crossbow, Dagger | [Windrunner](03_Jalur_Lincah/10_Windrunner.md) |


---

## ⚡ 5. Master Tabel Movepool & Pembelajaran Jurus (Lengkap 50 Kelas)

Di bawah ini tercantum seluruh jurus yang dipelajari secara alami oleh setiap kelas beserta pilar peran, konsumsi biaya, formula damage, efek status, dan ketersediaan **Gulungan Ilmu (Scroll)**:

### 🛡️ Movepool Jalur Fisik (Fighter Lineage - 16 Kelas)

#### 🔹 CID 1: Fighter (Tier 1 | Level Cap: 10)
> **Peran:** Petarung Melee Serbaguna | **Stat Growth:** `+0.8 STR, +0.6 VIT` | **Berkas Dokumen:** [01_Fighter.md](01_Jalur_Fisik/01_Fighter.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Power Strike** (`#12`) | P1: Single Target Finisher | `Skill` / `Neutral` | 12 SP | 1 Musuh | `a.atk * 1.5 - b.def * 0.5` | - | 📜 `Scroll: Power Strike` (`#400`) | Hantaman pedang dasar berdaya serang fisik tinggi. |
| Lv 3 | **Battle Cry** (`#13`) | P2: Utility / Buff / Stance | `Skill` / `None` | 10 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Battle Cry` (`#401`) | Memicu teriakan tempur: Meningkatkan ATK sebesar 20% selama 3 turn. |
| Lv 5 | **Wide Slash** (`#14`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 15 SP | Semua Musuh | `a.atk * 1.1 - b.def * 0.5` | - | 📜 `Scroll: Wide Slash` (`#402`) | Ayunan melingkar menghantam seluruh musuh. |
| Lv 7 | **Sunder Armor** (`#15`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 14 SP | 1 Musuh | `a.atk * 1.2 - b.def * 0.2` | Vulnerable (100%) | 📜 `Scroll: Sunder Armor` (`#403`) | Menghancurkan zirah musuh -> Mengakibatkan Vulnerable (Damage +30%). |


#### 🔹 CID 2: Warrior (Tier 2 | Level Cap: 30)
> **Peran:** Bruiser & Offense Frontliner | **Stat Growth:** `+1.2 STR, +1.0 VIT` | **Berkas Dokumen:** [02_Warrior.md](01_Jalur_Fisik/02_Warrior.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Heavy Impact** (`#16`) | P1: Single Target Finisher | `Skill` / `Neutral` | 18 SP | 1 Musuh | `a.atk * 2.0 - b.def * 0.4` | - | 📜 `Scroll: Heavy Impact` (`#404`) | Tebasan menghujam bumi berdaya rusak masif. |
| Lv 5 | **War Howl** (`#17`) | P2: Utility / Buff / Stance | `Skill` / `None` | 16 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: War Howl` (`#405`) | Raungan tempur: Meningkatkan ATK dan DEF sebesar 15% (3 turn). |
| Lv 10 | **Whirlwind Sweep** (`#18`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 22 SP | Semua Musuh | `a.atk * 1.5 - b.def * 0.4` | - | 📜 `Scroll: Whirlwind Sweep` (`#406`) | Putaran pedang beruntun menghantam seluruh musuh. |
| Lv 18 | **Shield Breaker** (`#19`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 20 SP | 1 Musuh | `a.atk * 1.6 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Shield Breaker` (`#407`) | Menghantam tameng musuh -> Mengakibatkan Vulnerable. |


#### 🔹 CID 3: Squire (Tier 2 | Level Cap: 30)
> **Peran:** Shield Tank & Protector | **Stat Growth:** `+1.2 VIT, +0.8 STR` | **Berkas Dokumen:** [03_Squire.md](01_Jalur_Fisik/03_Squire.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Heavy Shield Slam** (`#34`) | P1: Single Target Finisher | `Skill` / `Neutral` | 18 SP | 1 Musuh | `(a.atk * 0.7 + a.def * 1.0) - b.def * 0.4` | Stun (100%) | 📜 `Scroll: Heavy Shield Slam` (`#419`) | Hantaman perisai berat skala DEF -> Mengakibatkan Stun. |
| Lv 5 | **Challenging Roar** (`#35`) | P2: Utility / Buff / Stance | `Skill` / `None` | 15 SP | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Challenging Roar` (`#420`) | Tantangan perang -> Mengakibatkan Taunt (Agro) ke seluruh musuh. |
| Lv 10 | **Shield Wall** (`#36`) | P3: Multi-Target AoE | `Skill` / `None` | 20 SP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Shield Wall` (`#421`) | Dinding tameng: Mengurangi damage fisik yang diterima party -30%. |
| Lv 18 | **Intercept** (`#37`) | P4: Breaker / Status Infliction | `Skill` / `None` | 16 SP | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Intercept` (`#422`) | Pasang badan: Melindungi kawan sekarat dan menerima 50% damage-nya. |


#### 🔹 CID 4: Brawler (Tier 2 | Level Cap: 30)
> **Peran:** Combo Striker & Dodge Fighter | **Stat Growth:** `+1.0 STR, +1.0 AGI` | **Berkas Dokumen:** [04_Brawler.md](01_Jalur_Fisik/04_Brawler.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Flurry Punches** (`#67`) | P1: Single Target Finisher | `Skill` / `Neutral` | 18 SP | 1 Musuh | `(a.atk * 0.7 - b.def * 0.1) * 3` | - | 📜 `Scroll: Flurry Punches` (`#444`) | 3 rentetan pukulan cepat beruntun. |
| Lv 5 | **Adrenaline Surge** (`#68`) | P2: Utility / Buff / Stance | `Skill` / `None` | 15 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Adrenaline Surge` (`#445`) | Lonjakan adrenalin: Memulihkan 25% Max SP seketika. |
| Lv 10 | **Chi Blast** (`#69`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 16 SP | 1 Musuh | `a.atk * 1.8 - b.def * 0.2` | - | 📜 `Scroll: Chi Blast` (`#446`) | Tembakan hawa chi jarak dekat mengabaikan 20% DEF. |
| Lv 18 | **Nerve Strike** (`#70`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 20 SP | 1 Musuh | `a.atk * 1.5 - b.def * 0.3` | Paralyze (100%) | 📜 `Scroll: Nerve Strike` (`#447`) | Menotok saraf musuh -> Mengakibatkan Paralyze. |


#### 🔹 CID 5: Mercenary (Tier 3 | Level Cap: 40)
> **Peran:** Heavy Aggressive Bruiser | **Stat Growth:** `+1.6 STR, +1.2 VIT` | **Berkas Dokumen:** [05_Mercenary.md](01_Jalur_Fisik/05_Mercenary.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Brutal Cleave** (`#20`) | P1: Single Target Finisher | `Skill` / `Neutral` | 26 SP | 1 Musuh | `a.atk * 2.6 - b.def * 0.3` | Bleed (100%) | 📜 `Scroll: Brutal Cleave` (`#408`) | Tebasan brutal senjata berbilah -> Mengakibatkan Bleed (Pendarahan). |
| Lv 6 | **Bloodlust Rage** (`#21`) | P2: Utility / Buff / Stance | `Skill` / `None` | 22 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Bloodlust Rage` (`#409`) | Memasuki amarah tempur: Lifesteal memulihkan 15% damage dealt. |
| Lv 12 | **Cyclone Rupture** (`#22`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 30 SP | Semua Musuh | `a.atk * 2.0 - b.def * 0.3` | Bleed (100%) | 📜 `Scroll: Cyclone Rupture` (`#410`) | Tebasan topan melukai seluruh musuh -> Mengakibatkan Bleed. |
| Lv 22 | **Bone Crusher** (`#23`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 28 SP | 1 Musuh | `a.atk * 2.2 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Bone Crusher` (`#411`) | Menghancurkan tulang pelindung musuh -> Mengakibatkan Vulnerable. |


#### 🔹 CID 6: Knight (Tier 3 | Level Cap: 40)
> **Peran:** Fortress Defender & Counter Protector | **Stat Growth:** `+1.6 VIT, +1.2 STR` | **Berkas Dokumen:** [06_Knight.md](01_Jalur_Fisik/06_Knight.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Bastion Impact** (`#38`) | P1: Single Target Finisher | `Skill` / `Neutral` | 26 SP | 1 Musuh | `(a.atk * 0.8 + a.def * 1.5) - b.def * 0.3` | Stun (100%) | 📜 `Scroll: Bastion Impact` (`#423`) | Hantaman benteng tameng skala DEF tinggi -> Mengakibatkan Stun. |
| Lv 6 | **Knight's Challenge** (`#39`) | P2: Utility / Buff / Stance | `Skill` / `None` | 22 SP | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Knight's Challenge` (`#424`) | Provokasi ksatria: Mengunci seluruh musuh (Taunt) + Self DEF +25%. |
| Lv 12 | **Knight's Aegis** (`#40`) | P3: Multi-Target AoE | `Skill` / `None` | 28 SP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Knight's Aegis` (`#425`) | Perisai ksatria: Mengurangi seluruh damage diterima party -35%. |
| Lv 22 | **Vanguard Intercept** (`#41`) | P4: Breaker / Status Infliction | `Skill` / `None` | 24 SP | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Vanguard Intercept` (`#426`) | Pengalihan perlindungan: Mengalihkan serangan kawan + 30% Counter. |


#### 🔹 CID 7: Martial Artist (Tier 3 | Level Cap: 40)
> **Peran:** Chi Master & Fast Evasion Striker | **Stat Growth:** `+1.4 AGI, +1.4 STR` | **Berkas Dokumen:** [07_Martial_Artist.md](01_Jalur_Fisik/07_Martial_Artist.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Whirlwind Rush** (`#71`) | P1: Single Target Finisher | `Skill` / `Neutral` | 26 SP | 1 Musuh | `(a.atk * 0.65 - b.def * 0.1) * 4` | - | 📜 `Scroll: Whirlwind Rush` (`#448`) | 4 kombinasi pukulan dan tendangan kilat. |
| Lv 6 | **Dragon Stance** (`#72`) | P2: Utility / Buff / Stance | `Skill` / `None` | 22 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Stance` (`#449`) | Kuda-kuda naga: ATK +25%, AGI +20%, Counter Rate +30%. |
| Lv 12 | **Chi Shockwave** (`#73`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 24 SP | Semua Musuh | `a.atk * 1.6 - b.def * 0.2` | - | 📜 `Scroll: Chi Shockwave` (`#450`) | Gelombang chi melingkar menyapu seluruh musuh. |
| Lv 22 | **Meridian Lock** (`#74`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 28 SP | 1 Musuh | `a.atk * 2.0 - b.def * 0.2` | Paralyze (100%) | 📜 `Scroll: Meridian Lock` (`#451`) | Mengunci aliran darah -> Mengakibatkan Paralyze pasti. |


#### 🔹 CID 8: Champion (Tier 4 | Level Cap: 50)
> **Peran:** Offensive Juggernaut Tank | **Stat Growth:** `+1.8 STR, +1.6 VIT` | **Berkas Dokumen:** [08_Champion.md](01_Jalur_Fisik/08_Champion.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Sovereign Execution** (`#24`) | P1: Single Target Finisher | `Skill` / `Neutral` | 36 SP | 1 Musuh | `a.atk * 3.4 - b.def * 0.2` | - | 📜 `Scroll: Sovereign Execution` (`#412`) | Tebasan algojo kerajaan berdaya hancur dahsyat. |
| Lv 6 | **King's Dominion** (`#25`) | P2: Utility / Buff / Stance | `Skill` / `None` | 30 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: King's Dominion` (`#413`) | Wibawa sang raja: Meningkatkan ATK & DEF party sebesar 20% (3 turn). |
| Lv 15 | **Mandala Execution** (`#28`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 55 SP | 1 Musuh | `a.atk * 5.0 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tebasan penghakiman mandala dengan garansi Critical. |
| Lv 25 | **Kingdom's Wrath** (`#26`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 42 SP | Semua Musuh | `a.atk * 2.8 - b.def * 0.2` | - | 📜 `Scroll: Kingdom's Wrath` (`#414`) | Tebasan badai kerajaan menghancurkan seluruh barisan musuh. |
| Lv 35 | **Colossus Shatter** (`#27`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 38 SP | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Vulnerable (100%) | 📜 `Scroll: Colossus Shatter` (`#415`) | Menembus 50% DEF musuh -> Mengakibatkan Vulnerable. |


#### 🔹 CID 9: Dragoon (Tier 4 | Level Cap: 50)
> **Peran:** Aerial Dragoon & High-Mobility Boss Killer | **Stat Growth:** `+1.8 STR, +1.6 AGI` | **Berkas Dokumen:** [09_Dragoon.md](01_Jalur_Fisik/09_Dragoon.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Dragon Leap** (`#57`) | P1: Single Target Finisher | `Skill` / `Neutral` | 30 SP | 1 Musuh | `a.atk * 3.0 - b.def * 0.2` | - | 📜 `Scroll: Dragon Leap` (`#437`) | Melompat tinggi ke angkasa lalu menghujam dengan tombak naga. |
| Lv 6 | **Draconic Thrust** (`#58`) | P2: Utility / Buff / Stance | `Skill` / `Neutral` | 24 SP | 1 Musuh | `a.atk * 2.4 - b.def * 0.1` | - | 📜 `Scroll: Draconic Thrust` (`#438`) | Tikaman tombak naga menembus 35% DEF target. |
| Lv 15 | **Dragon King Roar** (`#61`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Fire` | 50 SP | Semua Musuh | `a.atk * 4.5 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Raungan naga purba membakar seisi ruangan. |
| Lv 25 | **Dragon Scale Guard** (`#59`) | P3: Multi-Target AoE | `Skill` / `None` | 20 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Scale Guard` (`#439`) | Sisik pelindung naga: Kebal efek status buruk + DEF +30%. |
| Lv 35 | **Wyvern Dive** (`#60`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 38 SP | Semua Musuh | `a.atk * 2.5 - b.def * 0.2` | - | 📜 `Scroll: Wyvern Dive` (`#440`) | Hantaman menyelam dari langit menyapu seluruh musuh. |


#### 🔹 CID 10: Paladin (Tier 4 | Level Cap: 50)
> **Peran:** Holy Guardian & Defensive Fortress | **Stat Growth:** `+1.8 VIT, +1.4 STR, +1.0 INT` | **Berkas Dokumen:** [10_Paladin.md](01_Jalur_Fisik/10_Paladin.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Aegis Smite** (`#42`) | P1: Single Target Finisher | `Skill` / `Holy` | 10 MP, 30 SP | 1 Musuh | `(a.atk * 0.9 + a.def * 1.8) - b.def * 0.2` | Stun (100%) | 📜 `Scroll: Aegis Smite` (`#427`) | Hantaman suci tameng cahaya -> Mengakibatkan Stun. |
| Lv 6 | **Divine Provocation** (`#43`) | P2: Utility / Buff / Stance | `Skill` / `Holy` | 15 MP, 20 SP | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Divine Provocation` (`#428`) | Provokasi ilahi: Taunt seluruh musuh + Party menerima damage -20%. |
| Lv 15 | **Garuda's Judgment** (`#46`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Holy` | 30 MP, 50 SP | Semua Musuh | `(a.def + a.mdf) * 3.5` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Sayap Garuda memayungi party, imun damage 1 turn + heal. |
| Lv 25 | **Bulwark of Light** (`#44`) | P3: Multi-Target AoE | `Skill` / `Holy` | 25 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Bulwark of Light` (`#429`) | Kubah cahaya suci: Melindungi seluruh party dari bahaya maut. |
| Lv 35 | **Aegis Retribution** (`#45`) | P4: Breaker / Status Infliction | `Skill` / `Holy` | 15 MP, 25 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Aegis Retribution` (`#430`) | Pembalasan perisai: Memantulkan 30% damage fisik kembali ke musuh. |


#### 🔹 CID 11: Monk (Tier 4 | Level Cap: 50)
> **Peran:** Asura Chi Burst & Evasion Master | **Stat Growth:** `+1.8 AGI, +1.6 STR` | **Berkas Dokumen:** [11_Monk.md](01_Jalur_Fisik/11_Monk.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Meteor Barrage** (`#75`) | P1: Single Target Finisher | `Skill` / `Neutral` | 36 SP | 1 Musuh | `(a.atk * 0.7 - b.def * 0.08) * 5` | - | 📜 `Scroll: Meteor Barrage` (`#452`) | 5 pukulan meteor berkecepatan supranatural. |
| Lv 6 | **Chi Hyper-Burst** (`#76`) | P2: Utility / Buff / Stance | `Skill` / `None` | 30 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Chi Hyper-Burst` (`#453`) | Pelepasan chi batin: Memulihkan 40% SP + Imun debuff (2 turn). |
| Lv 15 | **Asura Lotus Wrath** (`#79`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 50 SP | 1 Musuh | `a.atk * 5.2 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Amarah Asura menembus raga musuh tanpa sisa. |
| Lv 25 | **Buddha's Palm** (`#77`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 35 SP | Semua Musuh | `a.atk * 2.4 - b.def * 0.2` | - | 📜 `Scroll: Buddha's Palm` (`#454`) | Telapak sang Buddha menghantam tanah menekan seluruh musuh. |
| Lv 35 | **Sixty-Four Palms** (`#78`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 40 SP | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Stun (100%) | 📜 `Scroll: Sixty-Four Palms` (`#455`) | 64 totokan meridian menutup aliran hidup -> Mengakibatkan Stun. |


#### 🔹 CID 12: Berserker (Tier 5 | Level Cap: 60)
> **Peran:** Rage Berserker & World-Breaker Bruiser | **Stat Growth:** `+2.0 STR, +1.6 VIT` | **Berkas Dokumen:** [12_Berserker.md](01_Jalur_Fisik/12_Berserker.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Oblivion Guillotine** (`#29`) | P1: Single Target Finisher | `Skill` / `Neutral` | 48 SP | 1 Musuh | `a.atk * 4.2 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan pemenggal maut mengabaikan 30% DEF lawan. |
| Lv 8 | **Berserker Frenzy** (`#30`) | P2: Utility / Buff / Stance | `Skill` / `None` | 25 SP, 20% HP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Berserker Frenzy` (`#416`) | Pengorbanan darah: Korbankan 20% HP -> ATK +50% selama 3 turn. |
| Lv 20 | **Ragnarok World-Breaker** (`#33`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 60 SP | Semua Musuh | `a.atk * 5.5 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hantaman akhir dunia pembelah cakrawala. |
| Lv 32 | **Armor Sundering** (`#31`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 45 SP | 1 Musuh | `a.atk * 3.2 - b.def * 0.05` | Vulnerable (100%) | 📜 `Scroll: Armor Sundering` (`#417`) | Meremukkan total zirah musuh -> Mengakibatkan Vulnerable. |
| Lv 45 | **Cataclysm Tempest** (`#32`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 52 SP | Semua Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Cataclysm Tempest` (`#418`) | Badai kapak kehancuran menyapu seluruh medan laga. |


#### 🔹 CID 13: Death Knight (Tier 5 | Level Cap: 60)
> **Peran:** Dark Bastion & Soul Siphon Dread Knight | **Stat Growth:** `+2.0 VIT, +1.6 STR, +1.2 INT` | **Berkas Dokumen:** [13_Death_Knight.md](01_Jalur_Fisik/13_Death_Knight.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Abyssal Smite** (`#52`) | P1: Single Target Finisher | `Skill` / `Dark` | 20 MP, 35 SP | 1 Musuh | `a.atk * 3.5 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan kegelapan abadi menguras darah lawan. |
| Lv 8 | **Dread Provocation** (`#53`) | P2: Utility / Buff / Stance | `Skill` / `Dark` | 20 MP, 25 SP | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Dread Provocation` (`#434`) | Aura teror jurang: Taunt seluruh musuh + Kurangi ATK musuh -20%. |
| Lv 20 | **Apocalypse Unholy Wall** (`#56`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Dark` | 45 MP, 55 SP | Semua Musuh | `a.atk * 4.8 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tembok keputusasaan menelan seisi medan pertempuran. |
| Lv 32 | **Dark Bastion** (`#54`) | P3: Multi-Target AoE | `Skill` / `Dark` | 30 MP, 20 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dark Bastion` (`#435`) | Benteng kegelapan: Menyerap 40% incoming damage menjadi HP. |
| Lv 45 | **Soul Harvest Strike** (`#55`) | P4: Breaker / Status Infliction | `Skill` / `Dark` | 25 MP, 30 SP | 1 Musuh | `a.atk * 3.0 - b.def * 0.2` | - | 📜 `Scroll: Soul Harvest Strike` (`#436`) | Memanen jiwa musuh: Memulihkan 50% damage dealt menjadi HP. |


#### 🔹 CID 14: Holy Knight (Tier 5 | Level Cap: 60)
> **Peran:** Sanctuary Avatar & Immortal Holy Vanguard | **Stat Growth:** `+2.0 VIT, +1.6 INT, +1.4 STR` | **Berkas Dokumen:** [14_Holy_Knight.md](01_Jalur_Fisik/14_Holy_Knight.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Divine Judgement Strike** (`#47`) | P1: Single Target Finisher | `Skill` / `Holy` | 20 MP, 35 SP | 1 Musuh | `(a.atk * 1.5 + a.def * 2.0) - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tebasan cahaya penghakiman suci mutlak. |
| Lv 8 | **Holy Citadel Challenge** (`#48`) | P2: Utility / Buff / Stance | `Skill` / `Holy` | 25 MP, 25 SP | Semua Musuh | *Non-Damage / Buff* | Taunt (100%) | 📜 `Scroll: Holy Citadel Challenge` (`#431`) | Benteng suci abadi: Mengunci seluruh agro musuh + Regen HP party. |
| Lv 20 | **Avatar of Light Fortress** (`#51`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Holy` | 40 MP, 55 SP | Semua Kawan | `(a.def + a.mdf) * 4.5` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Menjelma menjadi benteng cahaya absolut tak tertembus. |
| Lv 32 | **Divine Sanctuary** (`#49`) | P3: Multi-Target AoE | `Skill` / `Holy` | 35 MP, 20 SP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Divine Sanctuary` (`#432`) | Kuil perlindungan ilahi: Party menerima damage -50% (2 turn). |
| Lv 45 | **Guardian Vow of Light** (`#50`) | P4: Breaker / Status Infliction | `Skill` / `Holy` | 20 MP, 30 SP | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Guardian Vow of Light` (`#433`) | Sumpah penjaga: Menyelamatkan kawan sekarat dari kematian. |


#### 🔹 CID 15: Brahma (Tier 5 | Level Cap: 60)
> **Peran:** Supreme Chi Incarnate & Meridian Annihilator | **Stat Growth:** `+2.0 AGI, +1.6 STR, +1.2 DEX` | **Berkas Dokumen:** [15_Brahma.md](01_Jalur_Fisik/15_Brahma.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **108 Lotus Strikes** (`#80`) | P1: Single Target Finisher | `Skill` / `Neutral` | 50 SP | 1 Musuh | `(a.atk * 0.6 - b.def * 0.05) * 8` | - | ⭐ **Eksklusif (Ultimate)** | 8 pukulan teratai suci garansi Critical. |
| Lv 8 | **State of Nirvana** (`#81`) | P2: Utility / Buff / Stance | `Skill` / `None` | 40 SP | Diri Sendiri | *Non-Damage / Buff* | - | ⭐ **Eksklusif (Ultimate)** | Kondisi nirwana: Memulihkan 100% SP + Kebal semua status (3 turn). |
| Lv 20 | **Supreme Chi Void** (`#84`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 60 SP | 1 Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Pukulan kehampaan absolut Brahma melenyapkan eksistensi. |
| Lv 32 | **Asura Wrath Wave** (`#82`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 46 SP | Semua Musuh | `a.atk * 3.2 - b.def * 0.15` | - | 📜 `Scroll: Asura Wrath Wave` (`#456`) | Ledakan hawa murni membabat seluruh musuh. |
| Lv 45 | **Meridian Annihilation** (`#83`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 48 SP | 1 Musuh | `a.atk * 3.8 - b.def * 0.05` | Stun (100%) | 📜 `Scroll: Meridian Annihilation` (`#457`) | Menghancurkan seluruh titik cakra lawan -> Mengakibatkan Stun. |


#### 🔹 CID 16: Sky Sovereign (Tier 5 | Level Cap: 60)
> **Peran:** Sky Conqueror & Celestial Skystrike Sovereign | **Stat Growth:** `+2.0 STR, +1.8 AGI` | **Berkas Dokumen:** [16_Sky_Sovereign.md](01_Jalur_Fisik/16_Sky_Sovereign.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Celestial Skystrike** (`#62`) | P1: Single Target Finisher | `Skill` / `Air` | 45 SP | 1 Musuh | `a.atk * 4.2 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Tikaman tombak cakrawala dari atas awan. |
| Lv 8 | **Gale Impalement** (`#63`) | P2: Utility / Buff / Stance | `Skill` / `Air` | 38 SP | 1 Musuh | `a.atk * 3.4 - b.def * 0.05` | - | 📜 `Scroll: Gale Impalement` (`#441`) | Hembusan badai menusuk menembus 50% DEF lawan. |
| Lv 20 | **Heavenly Dragon Descent** (`#66`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Air` | 60 SP | Semua Musuh | `a.atk * 5.8 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Turunnya naga kayangan meremukkan daratan. |
| Lv 32 | **Sovereign Dive** (`#64`) | P3: Multi-Target AoE | `Skill` / `Air` | 50 SP | Semua Musuh | `a.atk * 3.5 - b.def * 0.15` | - | 📜 `Scroll: Sovereign Dive` (`#442`) | Menukik dari langit laksana petir menyapu seluruh musuh. |
| Lv 45 | **Dragon King Awakening** (`#65`) | P4: Breaker / Status Infliction | `Skill` / `None` | 35 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon King Awakening` (`#443`) | Kebangkitan raja langit: Kecepatan (AGI) +40% dan Critical +30%. |


### 🔮 Movepool Jalur Sihir (Apprentice Lineage - 21 Kelas)

#### 🔹 CID 17: Apprentice (Tier 1 | Level Cap: 10)
> **Peran:** Inisiat Sihir Arcane Pemula | **Stat Growth:** `+0.8 INT, +0.6 DEX` | **Berkas Dokumen:** [01_Apprentice.md](02_Jalur_Sihir/01_Apprentice.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Arcane Bolt** (`#85`) | P1: Single Target Finisher | `Black Magic` / `Neutral` | 5 MP | 1 Musuh | `a.mat * 1.4 - b.mdf * 0.4` | - | 📜 `Scroll: Arcane Bolt` (`#458`) | Tembakan proyektil sihir murni. |
| Lv 3 | **Cinder Spark** (`#86`) | P2: Utility / Buff / Stance | `Black Magic` / `Fire` | 6 MP | 1 Musuh | `a.mat * 1.3 - b.mdf * 0.4` | Burn (100%) | 📜 `Scroll: Cinder Spark` (`#459`) | Percikan api panas -> Mengakibatkan Burn. |
| Lv 5 | **Frost Touch** (`#87`) | P3: Multi-Target AoE | `Black Magic` / `Ice` | 6 MP | 1 Musuh | `a.mat * 1.3 - b.mdf * 0.4` | Slow (100%) | 📜 `Scroll: Frost Touch` (`#460`) | Sentuhan hawa beku -> Mengakibatkan Slow. |
| Lv 7 | **Mana Barrier** (`#88`) | P4: Breaker / Status Infliction | `Black Magic` / `None` | 10 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Mana Barrier` (`#461`) | Perisai mana: Mengurangi magic damage diterima -25%. |


#### 🔹 CID 18: Magician (Tier 2 | Level Cap: 30)
> **Peran:** Multi-Elemental Caster | **Stat Growth:** `+1.2 INT, +0.8 DEX` | **Berkas Dokumen:** [02_Magician.md](02_Jalur_Sihir/02_Magician.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Flame Burst** (`#89`) | P1: Single Target Finisher | `Black Magic` / `Fire` | 14 MP | 1 Musuh | `a.mat * 2.0 - b.mdf * 0.3` | Burn (100%) | 📜 `Scroll: Flame Burst` (`#462`) | Ledakan bola api berkobar -> Mengakibatkan Burn. |
| Lv 5 | **Glacial Spike** (`#90`) | P2: Utility / Buff / Stance | `Black Magic` / `Ice` | 14 MP | 1 Musuh | `a.mat * 1.9 - b.mdf * 0.3` | Slow (100%) | 📜 `Scroll: Glacial Spike` (`#463`) | Tombak kristal es tajam -> Mengakibatkan Slow. |
| Lv 10 | **Lightning Bolt** (`#91`) | P3: Multi-Target AoE | `Black Magic` / `Electric` | 14 MP | 1 Musuh | `a.mat * 2.0 - b.mdf * 0.3` | Paralyze (100%) | 📜 `Scroll: Lightning Bolt` (`#464`) | Sambaran petir kilat -> Mengakibatkan Paralyze. |
| Lv 18 | **Aether Ward** (`#92`) | P4: Breaker / Status Infliction | `Black Magic` / `None` | 20 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Aether Ward` (`#465`) | Dinding eter: Menyerap 30% damage dialihkan memotong MP. |


#### 🔹 CID 19: Acolyte (Tier 2 | Level Cap: 30)
> **Peran:** Healer & Holy Blessing Support | **Stat Growth:** `+1.0 INT, +1.0 VIT` | **Berkas Dokumen:** [03_Acolyte.md](02_Jalur_Sihir/03_Acolyte.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Pray** (`#143`) | P1: Single Target Finisher | `White Magic` / `Holy` | 14 MP | Semua Kawan | `a.mat * 1.2 + 40` | - | 📜 `Scroll: Pray` (`#509`) | Doa pemulihan lembut untuk seluruh kawan. |
| Lv 5 | **Purify Status** (`#144`) | P2: Utility / Buff / Stance | `White Magic` / `None` | 12 MP | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Purify Status` (`#510`) | Menghapus 1 efek status buruk pada kawan. |
| Lv 10 | **Healing Light** (`#145`) | P3: Multi-Target AoE | `White Magic` / `Holy` | 16 MP | 1 Kawan | `a.mat * 3.2 + 150` | - | 📜 `Scroll: Healing Light` (`#511`) | Sinar suci memulihkan HP target secara signifikan. |
| Lv 18 | **Sacred Ward** (`#146`) | P4: Breaker / Status Infliction | `White Magic` / `Holy` | 18 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Sacred Ward` (`#512`) | Perisai doa: Meningkatkan MDF seluruh party +25%. |


#### 🔹 CID 20: Occultist (Tier 2 | Level Cap: 30)
> **Peran:** Dark Hexer & Siphon Caster | **Stat Growth:** `+1.0 INT, +1.0 LUK` | **Berkas Dokumen:** [04_Occultist.md](02_Jalur_Sihir/04_Occultist.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Hex of Agony** (`#167`) | P1: Single Target Finisher | `Black Magic` / `Dark` | 12 MP | 1 Musuh | `a.mat * 1.5 - b.mdf * 0.3` | Curse (100%) | 📜 `Scroll: Hex of Agony` (`#530`) | Kutukan rasa sakit -> Mengakibatkan Curse (Anti-Heal). |
| Lv 5 | **Blood Tap** (`#168`) | P2: Utility / Buff / Stance | `Black Magic` / `None` | 10% HP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Blood Tap` (`#531`) | Mengorbankan 10% HP -> Memulihkan 30% Max MP. |
| Lv 10 | **Dark Orb** (`#169`) | P3: Multi-Target AoE | `Black Magic` / `Dark` | 14 MP | 1 Musuh | `a.mat * 2.0 - b.mdf * 0.3` | - | 📜 `Scroll: Dark Orb` (`#532`) | Bola energi kegelapan menguras batin target. |
| Lv 18 | **Siphon Life** (`#170`) | P4: Breaker / Status Infliction | `Black Magic` / `Dark` | 18 MP | 1 Musuh | `a.mat * 1.8 - b.mdf * 0.3` | - | 📜 `Scroll: Siphon Life` (`#533`) | Menghisap darah musuh: Memulihkan 50% damage dealt. |


#### 🔹 CID 21: Mage (Tier 3 | Level Cap: 40)
> **Peran:** Master Elemental Specialist | **Stat Growth:** `+1.6 INT, +1.0 DEX` | **Berkas Dokumen:** [05_Mage.md](02_Jalur_Sihir/05_Mage.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Blazing Surge** (`#93`) | P1: Single Target Finisher | `Black Magic` / `Fire` | 28 MP | 1 Musuh | `a.mat * 2.6 - b.mdf * 0.2` | Burn (100%) | 📜 `Scroll: Blazing Surge` (`#466`) | Gelombang api membakar musuh -> Mengakibatkan Burn. |
| Lv 6 | **Permafrost Lance** (`#94`) | P2: Utility / Buff / Stance | `Black Magic` / `Ice` | 28 MP | 1 Musuh | `a.mat * 2.4 - b.mdf * 0.2` | Freeze (100%) | 📜 `Scroll: Permafrost Lance` (`#467`) | Tombak es purba -> Mengakibatkan Freeze (Membeku). |
| Lv 12 | **Thunderclap Surge** (`#95`) | P3: Multi-Target AoE | `Black Magic` / `Electric` | 28 MP | 1 Musuh | `a.mat * 2.5 - b.mdf * 0.2` | Paralyze (100%) | 📜 `Scroll: Thunderclap Surge` (`#468`) | Guntur menggelegar -> Mengakibatkan Paralyze. |
| Lv 22 | **Elemental Storm** (`#96`) | P4: Breaker / Status Infliction | `Black Magic` / `Neutral` | 38 MP | Semua Musuh | `a.mat * 2.2 - b.mdf * 0.2` | - | 📜 `Scroll: Elemental Storm` (`#469`) | Badai multi-elemen menyapu seluruh formasi musuh. |


#### 🔹 CID 22: Cleric (Tier 3 | Level Cap: 40)
> **Peran:** Party Sustain & Cleanse Healer | **Stat Growth:** `+1.4 INT, +1.4 VIT` | **Berkas Dokumen:** [06_Cleric.md](02_Jalur_Sihir/06_Cleric.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Silence Ray** (`#147`) | P1: Single Target Finisher | `White Magic` / `Holy` | 14 MP | 1 Musuh | `a.mat * 1.5 - b.mdf * 0.3` | Silence (100%) | 📜 `Scroll: Silence Ray` (`#513`) | Sinar suci penyegel mantra -> Mengakibatkan Silence. |
| Lv 5 | **Medica Wave** (`#148`) | P2: Utility / Buff / Stance | `White Magic` / `Holy` | 26 MP | Semua Kawan | `a.mat * 2.2 + 120` | - | 📜 `Scroll: Medica Wave` (`#514`) | Gelombang mukjizat menyembuhkan seluruh kawan. |
| Lv 10 | **Sacred Restoration** (`#149`) | P3: Multi-Target AoE | `White Magic` / `Holy` | 28 MP | 1 Kawan | `a.mat * 4.5 + 250` | - | 📜 `Scroll: Sacred Restoration` (`#515`) | Pemulihan berkah besar pada kawan sekarat. |
| Lv 18 | **Cleanse All** (`#150`) | P4: Breaker / Status Infliction | `White Magic` / `None` | 24 MP | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Cleanse All` (`#516`) | Menghapus seluruh efek status buruk pada target. |
| Lv 28 | **Raise** (`#151`) | P5: Jurus Pamungkas (Ultimate) | `White Magic` / `None` | 45 MP | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Raise` (`#517`) | Menghidupkan kawan yang gugur (Death) dengan 50% HP. |


#### 🔹 CID 23: Cultist (Tier 3 | Level Cap: 40)
> **Peran:** Soul Sacrifice & Minion Summoner | **Stat Growth:** `+1.4 INT, +1.4 LUK` | **Berkas Dokumen:** [07_Cultist.md](02_Jalur_Sihir/07_Cultist.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Curse of Doom** (`#171`) | P1: Single Target Finisher | `Black Magic` / `Dark` | 22 MP | 1 Musuh | `a.mat * 2.2 - b.mdf * 0.2` | Curse (100%) | 📜 `Scroll: Curse of Doom` (`#534`) | Kutukan kebinasaan mutlak -> Mengakibatkan Curse. |
| Lv 6 | **Blood Pact: Minion** (`#172`) | P2: Utility / Buff / Stance | `Summon` / `Dark` | 25 MP, 15% HP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Blood Pact: Minion` (`#535`) | Pakta darah: Korbankan 15% HP memanggil arwah kegelapan. |
| Lv 12 | **Soul Siphon** (`#173`) | P3: Multi-Target AoE | `Black Magic` / `Dark` | 26 MP | 1 Musuh | `a.mat * 2.4 - b.mdf * 0.2` | - | 📜 `Scroll: Soul Siphon` (`#536`) | Menghisap jiwa: Mengembalikan 60% damage dealt ke HP. |
| Lv 22 | **Shadow Miasma** (`#174`) | P4: Breaker / Status Infliction | `Black Magic` / `Dark` | 32 MP | Semua Musuh | `a.mat * 1.8 - b.mdf * 0.2` | Poison (100%) | 📜 `Scroll: Shadow Miasma` (`#537`) | Kabut racun gelap -> Mengakibatkan Poison & Blind. |


#### 🔹 CID 24: Elementalist - Pyromancer (Tier 4 | Level Cap: 50)
> **Peran:** Fire Burst & Burn Specialist | **Stat Growth:** `+1.8 INT, +1.2 DEX` | **Berkas Dokumen:** [10_Elementalist_Pyromancer.md](02_Jalur_Sihir/10_Elementalist_Pyromancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Inferno Pillar** (`#97`) | P1: Single Target Finisher | `Black Magic` / `Fire` | 45 MP | Semua Musuh | `a.mat * 2.8 - b.mdf * 0.2` | Burn (100%) | 📜 `Scroll: Inferno Pillar` (`#470`) | Pilar api neraka membakar semua musuh -> Mengakibatkan Burn. |
| Lv 6 | **Scorching Wave** (`#98`) | P2: Utility / Buff / Stance | `Black Magic` / `Fire` | 35 MP | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | - | 📜 `Scroll: Scorching Wave` (`#471`) | Gelombang panas menyengat langsung membakar titik vital. |
| Lv 15 | **Flame Shield** (`#99`) | P3: Multi-Target AoE | `Black Magic` / `Fire` | 30 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Flame Shield` (`#472`) | Perisai api: Melindungi diri + Membakar musuh yang memukul. |
| Lv 25 | **Hellfire Flare** (`#100`) | P4: Breaker / Status Infliction | `Black Magic` / `Fire` | 55 MP | 1 Musuh | `a.mat * 4.2 - b.mdf * 0.1` | - | 📜 `Scroll: Hellfire Flare` (`#473`) | Kobaran api neraka terdalam dengan daya musnah absolut. |


#### 🔹 CID 25: Elementalist - Hydromancer (Tier 4 | Level Cap: 50)
> **Peran:** Water Control & Sustain Caster | **Stat Growth:** `+1.8 INT, +1.4 VIT` | **Berkas Dokumen:** [11_Elementalist_Hydromancer.md](02_Jalur_Sihir/11_Elementalist_Hydromancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Tidal Torrent** (`#101`) | P1: Single Target Finisher | `Black Magic` / `Water` | 42 MP | Semua Musuh | `a.mat * 2.6 - b.mdf * 0.2` | - | 📜 `Scroll: Tidal Torrent` (`#474`) | Banjir bandang ombak laut menghantam seluruh musuh. |
| Lv 6 | **Aqua Jet** (`#102`) | P2: Utility / Buff / Stance | `Black Magic` / `Water` | 32 MP | 1 Musuh | `a.mat * 3.0 - b.mdf * 0.2` | - | 📜 `Scroll: Aqua Jet` (`#475`) | Semburan air bertekanan tinggi menembus 25% MDF. |
| Lv 15 | **Cleansing Mist** (`#103`) | P3: Multi-Target AoE | `White Magic` / `Water` | 35 MP | Semua Kawan | `a.mat * 1.5 + 100` | - | 📜 `Scroll: Cleansing Mist` (`#476`) | Kabut murni: Menyembuhkan party dan membersihkan debuff. |
| Lv 25 | **Abyssal Deluge** (`#104`) | P4: Breaker / Status Infliction | `Black Magic` / `Water` | 55 MP | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Abyssal Deluge` (`#477`) | Air bah samudra purba menenggelamkan seisi ruangan. |


#### 🔹 CID 26: Elementalist - Geomancer (Tier 4 | Level Cap: 50)
> **Peran:** Earth Barrier & Fortification Caster | **Stat Growth:** `+1.6 INT, +1.6 VIT` | **Berkas Dokumen:** [12_Elementalist_Geomancer.md](02_Jalur_Sihir/12_Elementalist_Geomancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Earth Shatter** (`#105`) | P1: Single Target Finisher | `Black Magic` / `Earth` | 42 MP | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | Stun (100%) | 📜 `Scroll: Earth Shatter` (`#478`) | Batu karang menghujam musuh -> Mengakibatkan Stun. |
| Lv 6 | **Stone Spire** (`#106`) | P2: Utility / Buff / Stance | `Black Magic` / `Earth` | 35 MP | 1 Musuh | `a.mat * 2.8 - b.mdf * 0.05` | - | 📜 `Scroll: Stone Spire` (`#479`) | Menombak tanah menembus 40% pertahanan sihir musuh. |
| Lv 15 | **Granite Wall** (`#107`) | P3: Multi-Target AoE | `Black Magic` / `Earth` | 30 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Granite Wall` (`#480`) | Dinding granit: Meningkatkan DEF dan MDF seluruh party +35%. |
| Lv 25 | **Cataclysm Quake** (`#108`) | P4: Breaker / Status Infliction | `Black Magic` / `Earth` | 55 MP | Semua Musuh | `a.mat * 3.6 - b.mdf * 0.1` | - | 📜 `Scroll: Cataclysm Quake` (`#481`) | Gempa bumi tektonik dahsyat meremukkan seluruh musuh. |


#### 🔹 CID 27: Elementalist - Aeromancer (Tier 4 | Level Cap: 50)
> **Peran:** Wind Mobility & Swift Gale Caster | **Stat Growth:** `+1.8 INT, +1.6 AGI` | **Berkas Dokumen:** [13_Elementalist_Aeromancer.md](02_Jalur_Sihir/13_Elementalist_Aeromancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Gale Tempest** (`#109`) | P1: Single Target Finisher | `Black Magic` / `Air` | 42 MP | Semua Musuh | `a.mat * 2.6 - b.mdf * 0.2` | Slow (100%) | 📜 `Scroll: Gale Tempest` (`#482`) | Puting beliung menghantam musuh -> Mengakibatkan Slow. |
| Lv 6 | **Zephyr Slice** (`#110`) | P2: Utility / Buff / Stance | `Black Magic` / `Air` | 32 MP | 1 Musuh | `a.mat * 3.0 - b.mdf * 0.15` | - | 📜 `Scroll: Zephyr Slice` (`#483`) | Bilah angin berkecepatan suara membelah musuh. |
| Lv 15 | **Tailwind Aura** (`#111`) | P3: Multi-Target AoE | `Black Magic` / `Air` | 28 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Tailwind Aura` (`#484`) | Aura angin buritan: Meningkatkan AGI dan Evasion party +30%. |
| Lv 25 | **Cyclone Cataclysm** (`#112`) | P4: Breaker / Status Infliction | `Black Magic` / `Air` | 55 MP | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Cyclone Cataclysm` (`#485`) | Topan badai raksasa menghisap dan meluluhlantakkan musuh. |


#### 🔹 CID 28: Elementalist - Electromancer (Tier 4 | Level Cap: 50)
> **Peran:** Lightning Shock & Voltage Burst Caster | **Stat Growth:** `+1.8 INT, +1.4 DEX` | **Berkas Dokumen:** [14_Elementalist_Electromancer.md](02_Jalur_Sihir/14_Elementalist_Electromancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Heaven's Fulmination** (`#113`) | P1: Single Target Finisher | `Black Magic` / `Electric` | 45 MP | Semua Musuh | `a.mat * 2.7 - b.mdf * 0.2` | Paralyze (100%) | 📜 `Scroll: Heaven's Fulmination` (`#486`) | Badai kilat langit menyengat seluruh musuh -> Paralyze. |
| Lv 6 | **Thunder Spear** (`#114`) | P2: Utility / Buff / Stance | `Black Magic` / `Electric` | 34 MP | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | Paralyze (100%) | 📜 `Scroll: Thunder Spear` (`#487`) | Tombak petir menembus musuh -> Mengakibatkan Paralyze. |
| Lv 15 | **Voltage Arc** (`#115`) | P3: Multi-Target AoE | `Black Magic` / `Electric` | 30 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Voltage Arc` (`#488`) | Medan tegangan tinggi: Kecepatan casting dan AGI +35%. |
| Lv 25 | **Judgement Storm** (`#116`) | P4: Breaker / Status Infliction | `Black Magic` / `Electric` | 55 MP | Semua Musuh | `a.mat * 4.0 - b.mdf * 0.1` | - | 📜 `Scroll: Judgement Storm` (`#489`) | Badai petir penghakiman meratakan medan laga. |


#### 🔹 CID 29: Elementalist - Cryomancer (Tier 4 | Level Cap: 50)
> **Peran:** Ice Freeze & CC Specialist Caster | **Stat Growth:** `+1.8 INT, +1.4 VIT` | **Berkas Dokumen:** [15_Elementalist_Cryomancer.md](02_Jalur_Sihir/15_Elementalist_Cryomancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Blizzard Tempest** (`#117`) | P1: Single Target Finisher | `Black Magic` / `Ice` | 45 MP | Semua Musuh | `a.mat * 2.6 - b.mdf * 0.2` | Freeze (100%) | 📜 `Scroll: Blizzard Tempest` (`#490`) | Badai salju area -> Mengakibatkan Slow & Freeze. |
| Lv 6 | **Frost Armor** (`#118`) | P2: Utility / Buff / Stance | `Black Magic` / `Ice` | 30 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Frost Armor` (`#491`) | Zirah es kristal: DEF/MDF +30% + Membekukan penyerang. |
| Lv 15 | **Ice Mirror** (`#119`) | P3: Multi-Target AoE | `Black Magic` / `Ice` | 32 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Ice Mirror` (`#492`) | Cermin es: Memantulkan 35% sihir musuh kembali ke pemantul. |
| Lv 25 | **Glacial Cataclysm** (`#120`) | P4: Breaker / Status Infliction | `Black Magic` / `Ice` | 55 MP | Semua Musuh | `a.mat * 3.9 - b.mdf * 0.1` | - | 📜 `Scroll: Glacial Cataclysm` (`#493`) | Bencana gletser purba membekukan seisi ruangan. |


#### 🔹 CID 30: Elementalist - Ferromancer (Tier 4 | Level Cap: 50)
> **Peran:** Metal Shard & Armored Battle Caster | **Stat Growth:** `+1.6 INT, +1.6 VIT, +1.2 STR` | **Berkas Dokumen:** [16_Elementalist_Ferromancer.md](02_Jalur_Sihir/16_Elementalist_Ferromancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Iron Spikes** (`#121`) | P1: Single Target Finisher | `Black Magic` / `Steel` | 42 MP | 1 Musuh | `a.mat * 3.2 - b.mdf * 0.1` | Bleed (100%) | 📜 `Scroll: Iron Spikes` (`#494`) | Paku baja cair menusuk musuh -> Mengakibatkan Bleed. |
| Lv 6 | **Magnetic Repulsion** (`#122`) | P2: Utility / Buff / Stance | `Black Magic` / `Steel` | 30 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Magnetic Repulsion` (`#495`) | Tolakan magnetis: Evasion terhadap serangan fisik +40%. |
| Lv 15 | **Steel Fortress** (`#123`) | P3: Multi-Target AoE | `Black Magic` / `Steel` | 35 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Steel Fortress` (`#496`) | Benteng baja eter: Meredam 35% physical damage party. |
| Lv 25 | **Polar Collision** (`#124`) | P4: Breaker / Status Infliction | `Black Magic` / `Steel` | 55 MP | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Polar Collision` (`#497`) | Tubrukan kutub magnet meluluhlantakkan struktur armor musuh. |


#### 🔹 CID 31: Elementalist - Echomancer (Tier 4 | Level Cap: 50)
> **Peran:** Sonic Vibration & Silence Disruption Caster | **Stat Growth:** `+1.8 INT, +1.2 DEX, +1.2 AGI` | **Berkas Dokumen:** [17_Elementalist_Echomancer.md](02_Jalur_Sihir/17_Elementalist_Echomancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Ultrasonic Pulse** (`#125`) | P1: Single Target Finisher | `Black Magic` / `Sound` | 40 MP | Semua Musuh | `a.mat * 2.5 - b.mdf * 0.2` | Silence (100%) | 📜 `Scroll: Ultrasonic Pulse` (`#498`) | Gelombang ultrasonik memekakkan telinga -> Silence. |
| Lv 6 | **Sonic Screech** (`#126`) | P2: Utility / Buff / Stance | `Black Magic` / `Sound` | 32 MP | 1 Musuh | `a.mat * 3.0 - b.mdf * 0.1` | Confuse (100%) | 📜 `Scroll: Sonic Screech` (`#499`) | Jeritan sonik menusuk gendang telinga -> Confuse. |
| Lv 15 | **Infrasonic Mute** (`#127`) | P3: Multi-Target AoE | `Black Magic` / `Sound` | 28 MP | 1 Musuh | *Non-Damage / Buff* | Silence (100%) | 📜 `Scroll: Infrasonic Mute` (`#500`) | Getaran infrasonik mematikan mantra -> Mengakibatkan Silence. |
| Lv 25 | **Vibrational Burst** (`#128`) | P4: Breaker / Status Infliction | `Black Magic` / `Sound` | 55 MP | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | - | 📜 `Scroll: Vibrational Burst` (`#501`) | Ledakan resonansi getaran memecahkan organ dalam lawan. |


#### 🔹 CID 32: Priest (Tier 4 | Level Cap: 50)
> **Peran:** High Priest of Sanctuary & Rebirth Healer | **Stat Growth:** `+1.6 INT, +1.6 VIT, +1.0 LUK` | **Berkas Dokumen:** [08_Priest.md](02_Jalur_Sihir/08_Priest.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Sanctified Benediction** (`#152`) | P1: Single Target Finisher | `White Magic` / `Holy` | 38 MP | Semua Kawan | `a.mat * 3.0 + 200` | - | 📜 `Scroll: Sanctified Benediction` (`#518`) | Berkah suci agung memulihkan HP seluruh party. |
| Lv 6 | **Radiant Salvation** (`#153`) | P2: Utility / Buff / Stance | `White Magic` / `Holy` | 42 MP | 1 Kawan | `a.mat * 6.0 + 400` | - | 📜 `Scroll: Radiant Salvation` (`#519`) | Penyelamatan jiwa memulihkan HP penuh 1 kawan. |
| Lv 15 | **Arise** (`#156`) | P5: Jurus Pamungkas (Ultimate) | `White Magic` / `None` | 65 MP | 1 Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Arise` (`#522`) | Membangkitkan kawan langsung dengan 100% HP penuh. |
| Lv 25 | **Holy Mute** (`#154`) | P3: Multi-Target AoE | `White Magic` / `Holy` | 24 MP | Semua Musuh | `a.mat * 1.8 - b.mdf * 0.2` | Silence (100%) | 📜 `Scroll: Holy Mute` (`#520`) | Kutukan suci menyegel seluruh sihir musuh -> Silence. |
| Lv 35 | **Sanctified Absolution** (`#155`) | P4: Breaker / Status Infliction | `White Magic` / `None` | 36 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Sanctified Absolution` (`#521`) | Membersihkan seluruh status buruk pada seluruh party! |


#### 🔹 CID 33: Necromancer (Tier 4 | Level Cap: 50)
> **Peran:** Undead Commander & Corpse Explosion Necromancer | **Stat Growth:** `+1.8 INT, +1.6 LUK` | **Berkas Dokumen:** [09_Necromancer.md](02_Jalur_Sihir/09_Necromancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Malice Affliction** (`#175`) | P1: Single Target Finisher | `Black Magic` / `Dark` | 36 MP | Semua Musuh | `a.mat * 2.4 - b.mdf * 0.2` | Curse (100%) | 📜 `Scroll: Malice Affliction` (`#538`) | Kutukan massal -> Mengakibatkan Curse ke seluruh musuh! |
| Lv 6 | **Abyssal Harvest** (`#176`) | P2: Utility / Buff / Stance | `Black Magic` / `Dark` | 40 MP | 1 Musuh | `a.mat * 3.4 - b.mdf * 0.1` | - | 📜 `Scroll: Abyssal Harvest` (`#539`) | Memanen nyawa musuh dengan lifesteal dahsyat. |
| Lv 15 | **Blood Pact: Commander** (`#177`) | P3: Multi-Target AoE | `Summon` / `Dark` | 40 MP, 20% HP | 1 Musuh | `a.mat * 3.5 - b.mdf * 0.1` | - | 📜 `Scroll: Blood Pact: Commander` (`#540`) | Pakta darah: Korbankan 20% HP memanggil Jenderal Iblis. |
| Lv 25 | **Corpse Explosion** (`#178`) | P4: Breaker / Status Infliction | `Black Magic` / `Dark` | 45 MP | Semua Musuh | `a.mat * 3.0 - b.mdf * 0.1` | - | 📜 `Scroll: Corpse Explosion` (`#541`) | Meledakkan energi mayat menghancurkan formasi lawan. |


#### 🔹 CID 34: Archmage (Tier 5 | Level Cap: 60)
> **Peran:** Grand Elemental Archmage & Meteor Cataclysm | **Stat Growth:** `+2.0 INT, +1.4 DEX` | **Berkas Dokumen:** [18_Archmage.md](02_Jalur_Sihir/18_Archmage.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Hellfire Cataclysm** (`#129`) | P1: Single Target Finisher | `Black Magic` / `Fire` | 60 MP | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Burn (100%) | ⭐ **Eksklusif (Ultimate)** | Bencana api terlarang membakar seluruh musuh -> Burn. |
| Lv 8 | **Absolute Zero** (`#130`) | P2: Utility / Buff / Stance | `Black Magic` / `Ice` | 60 MP | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Freeze (100%) | ⭐ **Eksklusif (Ultimate)** | Titik nol mutlak membekukan musuh seketika -> Freeze. |
| Lv 20 | **Apocalypse Meteorfall** (`#133`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 85 MP | Semua Musuh | `a.mat * 5.5 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hujan meteor kehancuran multi-elemen. |
| Lv 32 | **Judgement Thunderstorm** (`#131`) | P3: Multi-Target AoE | `Black Magic` / `Electric` | 60 MP | Semua Musuh | `a.mat * 3.8 - b.mdf * 0.1` | Paralyze (100%) | ⭐ **Eksklusif (Ultimate)** | Badai petir penghakiman menyengat seluruh medan -> Paralyze. |
| Lv 45 | **Aegis of the Archmage** (`#132`) | P4: Breaker / Status Infliction | `Black Magic` / `None` | 45 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Aegis of the Archmage` (`#502`) | Perisai agung penyihir: Imun damage sihir selama 1 turn. |


#### 🔹 CID 35: High Priest (Tier 5 | Level Cap: 60)
> **Peran:** Supreme Miracle & Divine Rebirth High Priest | **Stat Growth:** `+2.0 VIT, +1.8 INT` | **Berkas Dokumen:** [19_High_Priest.md](02_Jalur_Sihir/19_High_Priest.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Divine Miracle Shower** (`#157`) | P1: Single Target Finisher | `White Magic` / `Holy` | 55 MP | Semua Kawan | `a.mat * 4.0 + 350` | - | 📜 `Scroll: Divine Miracle Shower` (`#523`) | Hujan mukjizat menyembuhkan seluruh party secara masif. |
| Lv 8 | **Grace of Sang Hyang** (`#158`) | P2: Utility / Buff / Stance | `White Magic` / `Holy` | 60 MP | 1 Kawan | `a.mat * 8.0 + 800` | - | 📜 `Scroll: Grace of Sang Hyang` (`#524`) | Rahmat tertinggi Sang Hyang memulihkan jiwa dan raga. |
| Lv 20 | **Miracle of Rebirth** (`#161`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Holy` | 90 MP | Semua Kawan | `a.mat * 5.0 + 500` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Full Party Revive + Full HP Recovery. |
| Lv 32 | **Divine Exorcism** (`#159`) | P3: Multi-Target AoE | `White Magic` / `Holy` | 45 MP | 1 Musuh | `a.mat * 4.5 - b.mdf * 0.1` | - | 📜 `Scroll: Divine Exorcism` (`#525`) | Pengusiran roh jahat berdaya serang suci mutlak. |
| Lv 45 | **Mass Resurrection** (`#160`) | P4: Breaker / Status Infliction | `White Magic` / `None` | 80 MP | Semua Kawan | *Non-Damage / Buff* | - | ⭐ **Eksklusif (Ultimate)** | Membangkitkan seluruh kawan yang gugur di medan laga. |


#### 🔹 CID 36: Warlock (Tier 5 | Level Cap: 60)
> **Peran:** Netherworld Void Singularity Warlock | **Stat Growth:** `+2.0 INT, +1.6 LUK` | **Berkas Dokumen:** [20_Warlock.md](02_Jalur_Sihir/20_Warlock.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Curse of the Void** (`#179`) | P1: Single Target Finisher | `Black Magic` / `Dark` | 48 MP | Semua Musuh | `a.mat * 2.8 - b.mdf * 0.1` | Curse (100%) | ⭐ **Eksklusif (Ultimate)** | Kutukan kehampaan -> Mengakibatkan Curse & Vulnerable. |
| Lv 8 | **Void Singularity** (`#180`) | P2: Utility / Buff / Stance | `Black Magic` / `Dark` | 65 MP | Semua Musuh | `a.mat * 4.2 - b.mdf * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Singularitas lubang hitam menyedot seluruh HP musuh. |
| Lv 20 | **Calamity of the Netherworld** (`#183`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Dark` | 85 MP | Semua Musuh | `a.mat * 5.6 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Gerbang alam baka terbuka menelan seisi medan pertempuran. |
| Lv 32 | **Avatar of Demon Lord** (`#181`) | P3: Multi-Target AoE | `Summon` / `Dark` | 60 MP, 25% HP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Avatar of Demon Lord` (`#542`) | Korbankan 25% HP menjelma wujud penguasa neraka. |
| Lv 45 | **Netherworld Grasp** (`#182`) | P4: Breaker / Status Infliction | `Black Magic` / `Dark` | 55 MP | 1 Musuh | `a.mat * 4.0 - b.mdf * 0.05` | - | 📜 `Scroll: Netherworld Grasp` (`#543`) | Cengkeraman neraka menguras 80% HP musuh menjadi darah user. |


#### 🔹 CID 37: Shaman (Tier 5 | Level Cap: 60)
> **Peran:** Ancestral Totem & Primal Spirit Shaman | **Stat Growth:** `+1.8 INT, +1.6 VIT, +1.4 LUK` | **Berkas Dokumen:** [21_Shaman.md](02_Jalur_Sihir/21_Shaman.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Totem of Healing** (`#162`) | P1: Single Target Finisher | `White Magic` / `Earth` | 45 MP | Semua Kawan | `a.mat * 2.5 + 150` | - | 📜 `Scroll: Totem of Healing` (`#526`) | Menancapkan totem pemulihan alam untuk party. |
| Lv 8 | **Ancestral Spirit Ward** (`#163`) | P2: Utility / Buff / Stance | `White Magic` / `Earth` | 40 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Ancestral Spirit Ward` (`#527`) | Perlindungan arwah leluhur: Menolak 1 serangan fatal. |
| Lv 20 | **Totemic Communion of Ancestors** (`#166`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Holy` | 85 MP | Semua Kawan | `a.mat * 4.5 + 400` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Komuni arwah suci memberkati seisi party. |
| Lv 32 | **Nature's Wrath Shock** (`#164`) | P3: Multi-Target AoE | `Black Magic` / `Electric` | 50 MP | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Paralyze (100%) | 📜 `Scroll: Nature's Wrath Shock` (`#528`) | Kemarahan alam menyengat musuh -> Paralyze. |
| Lv 45 | **Blood Transfusion** (`#165`) | P4: Breaker / Status Infliction | `White Magic` / `None` | 35 MP | 1 Kawan | `a.mat * 3.5 + 200` | - | 📜 `Scroll: Blood Transfusion` (`#529`) | Mentransfer daya hidup menyembuhkan luka berat kawan. |


#### 🔹 CID 38: Dragon Aspect (Tier 5 | Level Cap: 60)
> **Peran:** Primordial Dragon Awakening & Breath Aspect | **Stat Growth:** `+1.8 INT, +1.6 STR, +1.6 VIT` | **Berkas Dokumen:** [22_Dragon_Aspect.md](02_Jalur_Sihir/22_Dragon_Aspect.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Draconic Roar** (`#134`) | P1: Single Target Finisher | `Black Magic` / `Fire` | 45 MP | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Burn (100%) | 📜 `Scroll: Draconic Roar` (`#503`) | Raungan naga purba menyemburkan kobaran api -> Burn. |
| Lv 8 | **Primordial Breath** (`#135`) | P2: Utility / Buff / Stance | `Black Magic` / `Electric` | 50 MP | 1 Musuh | `a.mat * 4.2 - b.mdf * 0.1` | Paralyze (100%) | 📜 `Scroll: Primordial Breath` (`#504`) | Hembusan napas petir naga purba -> Paralyze. |
| Lv 20 | **Breath of the Ancient Dragon** (`#138`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Fire` | 85 MP | Semua Musuh | `a.mat * 5.8 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Semburan nafas naga purba melahap alam semesta. |
| Lv 32 | **Dragon Wings Ward** (`#136`) | P3: Multi-Target AoE | `Black Magic` / `None` | 40 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Dragon Wings Ward` (`#505`) | Sayap naga memayungi party: Mengurangi seluruh damage -35%. |
| Lv 45 | **Draconic Awakening** (`#137`) | P4: Breaker / Status Infliction | `Black Magic` / `None` | 50 MP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Draconic Awakening` (`#506`) | Menjelma wujud naga: MAT & ATK +40% selama 3 turn. |


#### 🔹 CID 49: Chronomancer (Tier 6 | Level Cap: 70)
> **Peran:** Time Distortion & Chronos Apocalypse Master | **Stat Growth:** `+2.0 INT, +2.0 AGI, +1.6 DEX` | **Berkas Dokumen:** [23_Chronomancer.md](02_Jalur_Sihir/23_Chronomancer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Temporal Distortion** (`#139`) | P1: Single Target Finisher | `Black Magic` / `Neutral` | 55 MP | Semua Musuh | `a.mat * 3.5 - b.mdf * 0.1` | Slow (100%) | ⭐ **Eksklusif (Ultimate)** | Distorsi ruang waktu menunda giliran seluruh lawan -> Slow. |
| Lv 10 | **Grand Haste** (`#140`) | P2: Utility / Buff / Stance | `Black Magic` / `None` | 50 MP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Grand Haste` (`#507`) | Mempercepat waktu party: AGI +50% selama 3 turn. |
| Lv 25 | **Chronos Apocalypse: Time Stop** (`#142`) | P4: Breaker / Status Infliction | `Ultimate` / `Neutral` | 95 MP | Semua Musuh | `a.mat * 6.0 - b.mdf * 0.05` | Stun (100%) | ⭐ **Eksklusif (Ultimate)** | Ultimate: Menghentikan waktu total, musuh kehilangan giliran mutlak. |
| Lv 40 | **Rewind Fate** (`#141`) | P3: Multi-Target AoE | `White Magic` / `None` | 70 MP | Semua Kawan | `a.mat * 3.0 + 300` | - | 📜 `Scroll: Rewind Fate` (`#508`) | Memutar balik waktu: Memulihkan HP party ke kondisi semula. |


#### 🔹 CID 50: Void Incarnate (Tier 6 | Level Cap: 70)
> **Peran:** Void Incarnate & Absolute Matter Annihilator | **Stat Growth:** `+2.0 INT, +2.0 LUK, +1.6 VIT` | **Berkas Dokumen:** [24_Void_Incarnate.md](02_Jalur_Sihir/24_Void_Incarnate.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Event Horizon** (`#184`) | P1: Single Target Finisher | `Black Magic` / `Dark` | 65 MP | Semua Musuh | `a.mat * 4.0 - b.mdf * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Cakrawala peristiwa: Mengabaikan 50% MDF seluruh musuh. |
| Lv 10 | **Nihility Rupture** (`#185`) | P2: Utility / Buff / Stance | `Black Magic` / `Dark` | 70 MP | 1 Musuh | `a.mat * 4.8 - b.mdf * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Sobekan kehampaan kosmik mengabaikan 100% MDF lawan. |
| Lv 25 | **Void Annihilation: Absolute Zero Matter** (`#187`) | P4: Breaker / Status Infliction | `Ultimate` / `Dark` | 95 MP | Semua Musuh | `a.mat * 6.5` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Lenyapnya segala materi dan eksistensi di hadapan ketiadaan. |
| Lv 40 | **Black Hole Collapse** (`#186`) | P3: Multi-Target AoE | `Black Magic` / `Dark` | 80 MP | Semua Musuh | `a.mat * 4.5 - b.mdf * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Runtuhnya lubang hitam menelan seluruh musuh. |


### 🏹 Movepool Jalur Lincah (Scout Lineage - 13 Kelas)

#### 🔹 CID 39: Scout (Tier 1 | Level Cap: 10)
> **Peran:** Pengintai Alam & Penjelajah Cepat | **Stat Growth:** `+0.8 DEX, +0.8 AGI` | **Berkas Dokumen:** [01_Scout.md](03_Jalur_Lincah/01_Scout.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Quick Shot** (`#188`) | P1: Single Target Finisher | `Skill` / `Neutral` | 12 SP | 1 Musuh | `a.atk * 1.4 - b.def * 0.4` | - | 📜 `Scroll: Quick Shot` (`#544`) | Tembakan panah cepat jarak jauh. |
| Lv 1 | **Quick Stab** (`#189`) | P2: Utility / Buff / Stance | `Skill` / `Neutral` | 10 SP | 1 Musuh | `a.atk * 1.3 - b.def * 0.4` | - | 📜 `Scroll: Quick Stab` (`#545`) | Tikaman belati kilat memanfaatkan kelincahan. |
| Lv 4 | **Poison Tip** (`#190`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 12 SP | 1 Musuh | `a.atk * 1.2 - b.def * 0.3` | Poison (100%) | 📜 `Scroll: Poison Tip` (`#546`) | Melumuri racun pada senjata -> Mengakibatkan Poison. |
| Lv 6 | **Pocket Sand** (`#191`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 10 SP | 1 Musuh | `a.atk * 0.8 - b.def * 0.5` | Blind (100%) | 📜 `Scroll: Pocket Sand` (`#547`) | Melempar pasir ke mata -> Mengakibatkan Blind (HIT -50%). |


#### 🔹 CID 40: Archer (Tier 2 | Level Cap: 30)
> **Peran:** Precision Long-Range Marksman | **Stat Growth:** `+1.2 DEX, +0.8 AGI` | **Berkas Dokumen:** [02_Archer.md](03_Jalur_Lincah/02_Archer.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Pin Down** (`#192`) | P1: Single Target Finisher | `Skill` / `Neutral` | 14 SP | 1 Musuh | `a.atk * 1.4 - b.def * 0.3` | Slow (100%) | 📜 `Scroll: Pin Down` (`#548`) | Menembak kaki lawan -> Mengakibatkan Slow. |
| Lv 5 | **Piercing Arrow** (`#193`) | P2: Utility / Buff / Stance | `Skill` / `Neutral` | 18 SP | 1 Musuh | `a.atk * 2.0 - b.def * 0.2` | - | 📜 `Scroll: Piercing Arrow` (`#549`) | Tembakan busur menembus 25% DEF target. |
| Lv 10 | **Eagle Eye** (`#194`) | P3: Multi-Target AoE | `Skill` / `None` | 10 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Eagle Eye` (`#550`) | Fokus bidik: Hit Rate +30% & Critical Rate +20% (3 turn). |
| Lv 18 | **Scatter Shot** (`#195`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 20 SP | Semua Musuh | `a.atk * 1.3 - b.def * 0.4` | - | 📜 `Scroll: Scatter Shot` (`#551`) | Menembakkan hujan panah ke seluruh musuh. |


#### 🔹 CID 41: Thief (Tier 2 | Level Cap: 30)
> **Peran:** Stealth Infiltrator & Resource Stealer | **Stat Growth:** `+1.2 AGI, +0.8 DEX, +0.8 LUK` | **Berkas Dokumen:** [03_Thief.md](03_Jalur_Lincah/03_Thief.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Steal** (`#215`) | P1: Single Target Finisher | `Skill` / `None` | 8 SP | 1 Musuh | *Non-Damage / Buff* | - | 📜 `Scroll: Steal` (`#567`) | Peluang mencuri item atau koin Saka dari musuh. |
| Lv 5 | **Backstab** (`#216`) | P2: Utility / Buff / Stance | `Skill` / `Neutral` | 16 SP | 1 Musuh | `a.atk * 2.2 - b.def * 0.3` | - | 📜 `Scroll: Backstab` (`#568`) | Tikaman dari belakang, damage x1.75 jika target Blind/Stealth. |
| Lv 10 | **Mug** (`#217`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 14 SP | 1 Musuh | `a.atk * 1.5 - b.def * 0.3` | - | 📜 `Scroll: Mug` (`#569`) | Menyerang musuh sembari mencuri barang bawaannya. |
| Lv 18 | **Smoke Bomb** (`#218`) | P4: Breaker / Status Infliction | `Skill` / `None` | 16 SP | Semua Musuh | *Non-Damage / Buff* | Blind (100%) | 📜 `Scroll: Smoke Bomb` (`#570`) | Melempar bom asap pekat -> Mengakibatkan Blind ke seluruh musuh. |


#### 🔹 CID 42: Ranger (Tier 3 | Level Cap: 40)
> **Peran:** Wilderness Survival & Trap Specialist | **Stat Growth:** `+1.6 DEX, +1.2 AGI` | **Berkas Dokumen:** [04_Ranger.md](03_Jalur_Lincah/04_Ranger.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Hawkeye Precision** (`#196`) | P1: Single Target Finisher | `Skill` / `None` | 18 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Hawkeye Precision` (`#552`) | Presisi mata elang: Critical Damage +30% & AGI +20%. |
| Lv 6 | **Armor-Piercer Shot** (`#197`) | P2: Utility / Buff / Stance | `Skill` / `Neutral` | 26 SP | 1 Musuh | `a.atk * 2.6 - b.def * 0.15` | - | 📜 `Scroll: Armor-Piercer Shot` (`#553`) | Tembakan peremuk zirah mengabaikan 40% DEF lawan. |
| Lv 12 | **Snare Trap** (`#198`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 24 SP | Semua Musuh | `a.atk * 1.5 - b.def * 0.3` | Slow (100%) | 📜 `Scroll: Snare Trap` (`#554`) | Memasang jerat kawat -> Mengakibatkan Slow ke semua musuh. |
| Lv 22 | **Arrow Rain Tempest** (`#199`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 30 SP | Semua Musuh | `a.atk * 1.8 - b.def * 0.3` | - | 📜 `Scroll: Arrow Rain Tempest` (`#555`) | Badai panah lebat menekan seluruh barisan lawan. |


#### 🔹 CID 43: Rogue (Tier 3 | Level Cap: 40)
> **Peran:** Shadow Bleed & Evasive Dual Striker | **Stat Growth:** `+1.6 AGI, +1.2 DEX, +1.0 LUK` | **Berkas Dokumen:** [05_Rogue.md](03_Jalur_Lincah/05_Rogue.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Venom Strike** (`#219`) | P1: Single Target Finisher | `Skill` / `Neutral` | 18 SP | 1 Musuh | `a.atk * 1.8 - b.def * 0.3` | Poison (100%) | 📜 `Scroll: Venom Strike` (`#571`) | Serangan belati beracun -> Mengakibatkan Poison pasti. |
| Lv 6 | **Mutilate** (`#220`) | P2: Utility / Buff / Stance | `Skill` / `Neutral` | 24 SP | 1 Musuh | `a.atk * 2.6 - b.def * 0.2` | Bleed (100%) | 📜 `Scroll: Mutilate` (`#572`) | Tikaman belati ganda -> Mengakibatkan Bleed. |
| Lv 12 | **Shadow Meld** (`#221`) | P3: Multi-Target AoE | `Skill` / `None` | 20 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Shadow Meld` (`#573`) | Masuk mode Stealth: Evasion +60%, tidak dapat ditarget (1 turn). |
| Lv 22 | **Toxic Cascade** (`#222`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 26 SP | Semua Musuh | `a.atk * 1.6 - b.def * 0.2` | Poison (100%) | 📜 `Scroll: Toxic Cascade` (`#574`) | Tebasan berputar menebar racun -> Mengakibatkan Poison ke semua. |


#### 🔹 CID 44: Sniper (Tier 4 | Level Cap: 50)
> **Peran:** Ballista Sniper & Critical Executioner | **Stat Growth:** `+1.8 DEX, +1.4 AGI, +1.2 LUK` | **Berkas Dokumen:** [06_Sniper.md](03_Jalur_Lincah/06_Sniper.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Focus Energy** (`#200`) | P1: Single Target Finisher | `Skill` / `None` | 24 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Focus Energy` (`#556`) | Konsentrasi penuh: Serangan berikutnya dijamin Critical. |
| Lv 6 | **Dead Eye Shot** (`#201`) | P2: Utility / Buff / Stance | `Skill` / `Neutral` | 36 SP | 1 Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Dead Eye Shot` (`#557`) | Tembakan sniper mematikan ke titik vital, +40% Critical Rate. |
| Lv 15 | **Ballista Impact** (`#204`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 50 SP | 1 Musuh | `a.atk * 5.2 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Tembakan panah balista raksasa menghujam musuh. |
| Lv 25 | **Tendon Sever** (`#202`) | P3: Multi-Target AoE | `Skill` / `Neutral` | 32 SP | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Slow (100%) | 📜 `Scroll: Tendon Sever` (`#558`) | Memutus urat kaki musuh -> Mengakibatkan Slow berat. |
| Lv 35 | **Storm of Arrows** (`#203`) | P4: Breaker / Status Infliction | `Skill` / `Neutral` | 42 SP | Semua Musuh | `a.atk * 2.6 - b.def * 0.2` | - | 📜 `Scroll: Storm of Arrows` (`#559`) | Hujan panah beruntun mematikan ke seisi ruangan. |


#### 🔹 CID 45: Assassin (Tier 4 | Level Cap: 50)
> **Peran:** Lethal Shadow & Poison Assassin | **Stat Growth:** `+1.8 AGI, +1.6 DEX, +1.2 LUK` | **Berkas Dokumen:** [07_Assassin.md](03_Jalur_Lincah/07_Assassin.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Shadow Execution** (`#223`) | P1: Single Target Finisher | `Skill` / `Neutral` | 35 SP | 1 Musuh | `a.atk * 3.6 - b.def * 0.1` | - | 📜 `Scroll: Shadow Execution` (`#575`) | Tikaman maut ke titik vital dengan garansi Critical. |
| Lv 6 | **Shadow Clone Trick** (`#224`) | P2: Utility / Buff / Stance | `Skill` / `None` | 28 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Shadow Clone Trick` (`#576`) | Bayangan ilusi: Menghindar 100% dari serangan musuh berikutnya. |
| Lv 15 | **Omnislash Shadow Dance** (`#227`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 55 SP | Semua Musuh | `a.atk * 4.8 - b.def * 0.1` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Berpindah di antara bayangan menebas seisi ruangan. |
| Lv 25 | **Abyssal Plague** (`#225`) | P3: Multi-Target AoE | `Skill` / `Dark` | 36 SP | 1 Musuh | `a.atk * 2.8 - b.def * 0.1` | Poison (100%) | 📜 `Scroll: Abyssal Plague` (`#577`) | Racun kutukan jurang maut -> Mengakibatkan Poison & Curse. |
| Lv 35 | **Toxic Fog** (`#226`) | P4: Breaker / Status Infliction | `Skill` / `None` | 34 SP | Semua Musuh | *Non-Damage / Buff* | Blind (100%) | 📜 `Scroll: Toxic Fog` (`#578`) | Kabut racun pekat -> Mengakibatkan Blind & Poison ke seluruh musuh. |


#### 🔹 CID 46: Beastmaster (Tier 5 | Level Cap: 60)
> **Peran:** Behemoth Commander & Primordial Beastmaster | **Stat Growth:** `+1.8 DEX, +1.8 VIT, +1.4 STR` | **Berkas Dokumen:** [08_Beastmaster.md](03_Jalur_Lincah/08_Beastmaster.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Call of Lupine** (`#205`) | P1: Single Target Finisher | `Summon` / `Neutral` | 35 SP | 1 Musuh | `a.atk * 3.2 - b.def * 0.1` | Bleed (100%) | 📜 `Scroll: Call of Lupine` (`#560`) | Komando serigala buas menerkam mangsa -> Bleed. |
| Lv 8 | **Falcon Strike** (`#206`) | P2: Utility / Buff / Stance | `Skill` / `Neutral` | 32 SP | 1 Musuh | `a.atk * 3.0 - b.def * 0.1` | Blind (100%) | 📜 `Scroll: Falcon Strike` (`#561`) | Serangan rajawali menukik membutakan musuh -> Blind. |
| Lv 20 | **Wrath of the Wild Primordial** (`#209`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 60 SP | Semua Musuh | `a.atk * 5.5 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Amarah satwa liar primordial menginjak-injak musuh. |
| Lv 32 | **Wild Stride Aura** (`#207`) | P3: Multi-Target AoE | `Skill` / `None` | 30 SP | Semua Kawan | *Non-Damage / Buff* | - | 📜 `Scroll: Wild Stride Aura` (`#562`) | Aura keliaran alam: Meningkatkan ATK dan AGI party +25%. |
| Lv 45 | **Behemoth Command** (`#208`) | P4: Breaker / Status Infliction | `Summon` / `Neutral` | 45 SP | Semua Musuh | `a.atk * 3.8 - b.def * 0.1` | - | 📜 `Scroll: Behemoth Command` (`#563`) | Auman monster purba meremukkan seluruh lawan. |


#### 🔹 CID 47: Shadow Walker (Tier 5 | Level Cap: 60)
> **Peran:** Thousand Blades & Eclipse Shadow Walker | **Stat Growth:** `+2.0 AGI, +1.6 DEX, +1.4 LUK` | **Berkas Dokumen:** [09_Shadow_Walker.md](03_Jalur_Lincah/09_Shadow_Walker.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Phantom Assassinate** (`#228`) | P1: Single Target Finisher | `Skill` / `Neutral` | 46 SP | 1 Musuh | `a.atk * 4.6 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Tikaman siluman melenyapkan musuh, menembus 50% DEF. |
| Lv 8 | **Shadow Eclipse** (`#229`) | P2: Utility / Buff / Stance | `Skill` / `Dark` | 40 SP | Semua Musuh | `a.atk * 2.5 - b.def * 0.1` | Blind (100%) | 📜 `Scroll: Shadow Eclipse` (`#579`) | Gerhana bayangan menenggelamkan arena -> Blind seluruh lawan. |
| Lv 20 | **Thousand Blades of Death** (`#232`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Neutral` | 60 SP | Semua Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Ribuan bilah bayangan memenggal seluruh musuh. |
| Lv 32 | **Phantom Step** (`#230`) | P3: Multi-Target AoE | `Skill` / `None` | 35 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Phantom Step` (`#580`) | Langkah hantu: Kecepatan (AGI) +50% dan Critical +40%. |
| Lv 45 | **Death Mark Extraction** (`#231`) | P4: Breaker / Status Infliction | `Skill` / `Dark` | 50 SP | 1 Musuh | `a.atk * 3.8 - b.def * 0.05` | - | 📜 `Scroll: Death Mark Extraction` (`#581`) | Mengekstrak tanda maut: Memulihkan 50% damage dealt ke HP user. |


#### 🔹 CID 48: Windrunner (Tier 5 | Level Cap: 60)
> **Peran:** Sonic Tempest & Celestial Windrunner | **Stat Growth:** `+2.0 DEX, +1.8 AGI` | **Berkas Dokumen:** [10_Windrunner.md](03_Jalur_Lincah/10_Windrunner.md)

| Level | Nama Jurus | Pilar Tempur | Tipe / Elemen | Biaya | Target | Formula Kerusakan / Skala | Efek Status / Tambahan | Status Scroll | Deskripsi Taktis |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| Lv 1 | **Stormbreaker Snipe** (`#210`) | P1: Single Target Finisher | `Skill` / `Air` | 48 SP | 1 Musuh | `a.atk * 4.5 - b.def * 0.0` | - | ⭐ **Eksklusif (Ultimate)** | Tembakan panah badai mengabaikan 100% DEF lawan. |
| Lv 8 | **Tempest Volley** (`#211`) | P2: Utility / Buff / Stance | `Skill` / `Air` | 45 SP | Semua Musuh | `a.atk * 3.4 - b.def * 0.1` | - | 📜 `Scroll: Tempest Volley` (`#564`) | Hujan anak panah berkecepatan angin topan. |
| Lv 20 | **Celestial Ballista Impact** (`#214`) | P5: Jurus Pamungkas (Ultimate) | `Ultimate` / `Air` | 60 SP | 1 Musuh | `a.atk * 6.0 - b.def * 0.05` | - | ⭐ **Eksklusif (Ultimate)** | Ultimate: Hantaman panah langit membelah ruang dan waktu. |
| Lv 32 | **Gale Step** (`#212`) | P3: Multi-Target AoE | `Skill` / `Air` | 28 SP | Diri Sendiri | *Non-Damage / Buff* | - | 📜 `Scroll: Gale Step` (`#565`) | Langkah topan: Evasion +50% dan Kecepatan AGI +40%. |
| Lv 45 | **Sonic Gale Destruction** (`#213`) | P4: Breaker / Status Infliction | `Skill` / `Air` | 52 SP | 1 Musuh | `a.atk * 4.2 - b.def * 0.05` | - | 📜 `Scroll: Sonic Gale Destruction` (`#566`) | Tembakan supersonik berdaya ledak angin raksasa. |

