---
title: Database_Master_Items_README
tags:
  - Sistem_Game_Ekonomi
  - Items
  - Database
  - Master
---

# 📦 Database Master Item & Inventaris Nusvanir

Selamat datang di repositori database resmi item, barang konsumsi, bahan baku penempaan, barang berharga, dan barang kunci untuk proyek **Nusvanir RPG (Turn-Based System)**.

Total seluruh katalog item inti game terdiri dari **109 Item Terstruktur** yang terbagi rapi ke dalam 5 kategori fungsional, ditambah **182 Scroll Pusaka (TM)** dan **4 Kitab Grimoire Lapangan** yang terintegrasi langsung dengan 50 kelas resmi.

---

## 🗂️ Struktur Direktori Database Items

| Berkas Dokumen | Kategori Item | Rentang ID | Jumlah | Ruang Lingkup & Fungsi Utama |
|---|---|:---:|:---:|---|
| [01_Consumables.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/06_Sistem%20Game%20&%20Ekonomi/Items/01_Consumables.md) | **Consumable** | **#01 – #29** | 29 Item | Pemulih HP/MP/SP (Tier 1–3), Elixir (Tier 1–2), Phoenix Feather, 10 Obat Penawar Status Kanonikal, 5 Tonik Buff Tempur, dan Smoke Bomb. |
| [02_Materials.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/06_Sistem%20Game%20&%20Ekonomi/Items/02_Materials.md) | **Material** | **#30 – #62** | 33 Item | Bahan baku tempa linier Tier 1–5: 5 Logam, 5 Kayu, 5 Kulit/Sisik, 5 Kain/Serat, 5 Herbal Farmasi, dan 8 Inti Monster Elemen. |
| [03_Forge_&_Enhancement.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/06_Sistem%20Game%20&%20Ekonomi/Items/03_Forge_&_Enhancement.md) | **Forge** | **#63 – #87** | 25 Item | Kristal soket 6 Base Stat (STR, INT, DEX, AGI, VIT, LUK - Tier 1–3), 3 Kristal Vitalitas (HP, MP, SP), Batu Tempa (Enhance Stone), dan Socket Chisel. |
| [04_Valuables.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/06_Sistem%20Game%20&%20Ekonomi/Items/04_Valuables.md) | **Valuable** | **#88 – #97** | 10 Item | Bongkahan logam mulia (Tembaga, Perak, Emas), permata bernilai tinggi (Ruby, Sapphire, Emerald, Diamond), dan trofi fosil naga purba. |
| [05_Key_Items.md](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/06_Sistem%20Game%20&%20Ekonomi/Items/05_Key_Items.md) | **Key Item** | **#98 – #109** | 12 Item | 8 Pakta Darah Iblis Necromancer, Lencana Gilda, Kunci Reruntuhan Purba, Peta Dunia 11 Region, dan Serpihan Memori Gerhana Abadi. |
| [Katalog Movepool Kelas](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/06_Sistem%20Game%20&%20Ekonomi/Class/02_Nusvanir_Master_Skills_Movepools.csv) | **Scroll Pusaka (TM)** | **#400 – #581** | 182 Item | 182 Gulungan ilmu resmi yang mengajarkan skill tempur permanen kepada 50 kelas kompatibel. |
| [Katalog Grimoire](file:///mnt/DC9EA2C29EA29494/Nusvanir_Vault/06_Sistem%20Game%20&%20Ekonomi/Class/03_Nusvanir_Field_Grimoires.csv) | **Grimoire Lapangan** | **#582 – #585** | 4 Item | 4 Kitab pusaka permanen penjelajahan dunia (*Lumos, Garuda's Wings, Trailblaze, Water Strider*). |

---

## 🪙 Standarisasi Mata Uang & Aturan Valuasi Ekonomi (Saka)

| Tingkatan Koin Saka | Bahan Mineral Logam | Nilai Konversi Standar | Penggunaan Ekonomi |
|---|---|---|---|
| **Saka Tamra** | Tembaga (*Copper*) | **1 Tamra** (Koin Dasar) | Kebutuhan hidup sehari-hari, konsumsi pemula, transaksi mikro rakyat jelata. |
| **Saka Rajata** | Perak (*Silver*) | **1 Saka Rajata = 100 Saka Tamra** | Standar perdagangan petualang, perlengkapan menengah, komoditas umum. |
| **Saka Kencana** | Emas (*Gold*) | **1 Saka Kencana = 100 Rajata = 10,000 Tamra** | Senjata pusaka tinggi, material epik/mitos, transaksi makro bangsawan dan gilda. |

---

## ⚖️ Kebijakan Penjualan Kembali ke Toko (Sell Ratio)

| Kategori Item | Rasio Harga Jual | Alasan Desain Gameplay |
|---|:---:|---|
| **Consumables (Konsumsi & Obat)** | **40% (0.4x)** | Mencegah eksploitasi arbitrase belanja toko (*anti-flipping*). |
| **Materials (Bahan Baku)** | **50% (0.5x)** | Nilai wajar pengembalian modal ekstraksi sumber daya alam petualang. |
| **Forge (Kristal & Batu Tempa)** | **50% (0.5x)** | Nilai wajar pengembalian modal hasil penambangan dan lelang. |
| **Valuables (Barang Berharga)** | **100% (1.0x)** | Komoditas murni konversi uang Saka dari hasil jarahan pertempuran. |
| **Key Items (Barang Kunci)** | **0% (Unsellable)** | Melindungi pemain dari kehilangan item jalan cerita atau kontrak kelas esensial. |
