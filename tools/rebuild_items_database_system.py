#!/usr/bin/env python3
"""
tools/rebuild_items_database_system.py
Rebuilds Items.json, updates documentation in 06_Sistem Game & Ekonomi/Items/,
updates Enemies.json drop references, and synchronizes with mirror repository.
"""

import json
import os
import shutil
from pathlib import Path

VAULT_ROOT = Path("/mnt/DC9EA2C29EA29494/Nusvanir_Vault")
GAME_PROJECT = VAULT_ROOT / "Game Project/Tales of The Dark Time"
MIRROR_PROJECT = Path("/mnt/DC9EA2C29EA29494/Project/Tales of The Dark Time/Tales of The Dark Time")
DATA_DIR = GAME_PROJECT / "data"
BACKUP_DIR = DATA_DIR / "backups"
ITEMS_DOC_DIR = VAULT_ROOT / "06_Sistem Game & Ekonomi/Items"

BACKUP_DIR.mkdir(parents=True, exist_ok=True)
ITEMS_DOC_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load existing Items.json to preserve scrolls (#400..#581) and grimoires (#582..#585)
with open(DATA_DIR / "Items.json", "r", encoding="utf-8") as f:
    existing_items = json.load(f)

# Backup current Items.json and Enemies.json
shutil.copy2(DATA_DIR / "Items.json", BACKUP_DIR / "Items.json.pre_item_revamp.bak")
shutil.copy2(DATA_DIR / "Enemies.json", BACKUP_DIR / "Enemies.json.pre_item_revamp.bak")
print("[Backup] Backed up Items.json and Enemies.json")

# Define 109 new items
items_catalog = [
    # -------------------------------------------------------------
    # CONSUMABLES (1 - 29)
    # -------------------------------------------------------------
    {
        "id": 1,
        "name": "Potion",
        "description": "Ramuan obat dasar penutup luka dan pemulih sedikit darah.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 50,
        "animationId": 41,
        "iconIndex": 176,
        "effects": [{"code": 11, "dataId": 0, "value1": 0, "value2": 200}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - HP>\n<NUSV Tier: 1>\n<Price Buy: 50 Tamra>\n<Price Sell: 20 Tamra>"
    },
    {
        "id": 2,
        "name": "Hi-Potion",
        "description": "Ramuan pekat berkhasiat tinggi pemulih separuh darah.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 250,
        "animationId": 42,
        "iconIndex": 176,
        "effects": [{"code": 11, "dataId": 0, "value1": 0, "value2": 800}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - HP>\n<NUSV Tier: 2>\n<Price Buy: 250 Tamra>\n<Price Sell: 100 Tamra>"
    },
    {
        "id": 3,
        "name": "Max Potion",
        "description": "Eliksir darah murni yang menyembuhkan total seluruh luka fisik.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 10000,
        "animationId": 42,
        "iconIndex": 176,
        "effects": [{"code": 11, "dataId": 0, "value1": 1.0, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - HP>\n<NUSV Tier: 3>\n<Price Buy: 10000 Tamra>\n<Price Sell: 4000 Tamra>"
    },
    {
        "id": 4,
        "name": "Ether",
        "description": "Cairan bening penyegar aliran mana dan fokus mantra dasar.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 80,
        "animationId": 41,
        "iconIndex": 177,
        "effects": [{"code": 12, "dataId": 0, "value1": 0, "value2": 50}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - MP>\n<NUSV Tier: 1>\n<Price Buy: 80 Tamra>\n<Price Sell: 32 Tamra>"
    },
    {
        "id": 5,
        "name": "Hi-Ether",
        "description": "Ekstrak kristal mana pekat pemulih cadangan energi sihir.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 400,
        "animationId": 42,
        "iconIndex": 177,
        "effects": [{"code": 12, "dataId": 0, "value1": 0, "value2": 150}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - MP>\n<NUSV Tier: 2>\n<Price Buy: 400 Tamra>\n<Price Sell: 160 Tamra>"
    },
    {
        "id": 6,
        "name": "Max Ether",
        "description": "Mata air aether mistis yang memulihkan total energi sihir.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 15000,
        "animationId": 42,
        "iconIndex": 177,
        "effects": [{"code": 12, "dataId": 0, "value1": 1.0, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - MP>\n<NUSV Tier: 3>\n<Price Buy: 15000 Tamra>\n<Price Sell: 6000 Tamra>"
    },
    {
        "id": 7,
        "name": "Stamina Drop",
        "description": "Tetesan tonik penyegar napas pemulih stamina fisik dasar.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 60,
        "animationId": 41,
        "iconIndex": 178,
        "effects": [{"code": 13, "dataId": 0, "value1": 25, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - SP>\n<NUSV Tier: 1>\n<Price Buy: 60 Tamra>\n<Price Sell: 24 Tamra>"
    },
    {
        "id": 8,
        "name": "Hi-Stamina",
        "description": "Ramuan ginseng gunung pengembali stamina jurus tempur.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 300,
        "animationId": 42,
        "iconIndex": 178,
        "effects": [{"code": 13, "dataId": 0, "value1": 60, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - SP>\n<NUSV Tier: 2>\n<Price Buy: 300 Tamra>\n<Price Sell: 120 Tamra>"
    },
    {
        "id": 9,
        "name": "Max Stamina",
        "description": "Tonik purba pembakar stamina hingga kapasitas maksimal.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 12000,
        "animationId": 42,
        "iconIndex": 178,
        "effects": [{"code": 13, "dataId": 0, "value1": 100, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - SP>\n<NUSV Tier: 3>\n<Price Buy: 12000 Tamra>\n<Price Sell: 4800 Tamra>"
    },
    {
        "id": 10,
        "name": "Elixir",
        "description": "Ramuan gabungan yang menyegarkan separuh darah, mana, dan stamina.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 30000,
        "animationId": 43,
        "iconIndex": 179,
        "effects": [
            {"code": 11, "dataId": 0, "value1": 0.5, "value2": 0},
            {"code": 12, "dataId": 0, "value1": 0.5, "value2": 0},
            {"code": 13, "dataId": 0, "value1": 50, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - All>\n<NUSV Tier: 1>\n<Price Buy: 30000 Tamra>\n<Price Sell: 12000 Tamra>"
    },
    {
        "id": 11,
        "name": "Max Elixir",
        "description": "Mukjizat surgawi yang memulihkan penuh seluruh HP, MP, dan SP.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 80000,
        "animationId": 44,
        "iconIndex": 179,
        "effects": [
            {"code": 11, "dataId": 0, "value1": 1.0, "value2": 0},
            {"code": 12, "dataId": 0, "value1": 1.0, "value2": 0},
            {"code": 13, "dataId": 0, "value1": 100, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Recovery - All>\n<NUSV Tier: 2>\n<Price Buy: 80000 Tamra>\n<Price Sell: 32000 Tamra>"
    },
    {
        "id": 12,
        "name": "Phoenix Feather",
        "description": "Bulu unggas api pemanggil sukma petualang yang gugur.",
        "itypeId": 1,
        "consumable": True,
        "scope": 9,
        "occasion": 0,
        "price": 500,
        "animationId": 49,
        "iconIndex": 180,
        "effects": [
            {"code": 22, "dataId": 1, "value1": 1.0, "value2": 0},
            {"code": 11, "dataId": 0, "value1": 0.3, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Revival>\n<NUSV Tier: 1>\n<Price Buy: 500 Tamra>\n<Price Sell: 200 Tamra>"
    },
    {
        "id": 13,
        "name": "Sacred Tear",
        "description": "Air mata suci yang membangkitkan sekutu dengan kekuatan penuh.",
        "itypeId": 1,
        "consumable": True,
        "scope": 9,
        "occasion": 0,
        "price": 40000,
        "animationId": 50,
        "iconIndex": 180,
        "effects": [
            {"code": 22, "dataId": 1, "value1": 1.0, "value2": 0},
            {"code": 11, "dataId": 0, "value1": 1.0, "value2": 0},
            {"code": 13, "dataId": 0, "value1": 100, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Revival>\n<NUSV Tier: 2>\n<Price Buy: 40000 Tamra>\n<Price Sell: 16000 Tamra>"
    },
    {
        "id": 14,
        "name": "Antidote",
        "description": "Penawar herbal penetral bisa racun dalam aliran darah.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 40,
        "animationId": 45,
        "iconIndex": 185,
        "effects": [
            {"code": 22, "dataId": 4, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 21, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 40 Tamra>\n<Price Sell: 16 Tamra>"
    },
    {
        "id": 15,
        "name": "Burn Salve",
        "description": "Salep dingin pereda perih luka bakar kobaran api.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 50,
        "animationId": 45,
        "iconIndex": 185,
        "effects": [
            {"code": 22, "dataId": 5, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 50 Tamra>\n<Price Sell: 20 Tamra>"
    },
    {
        "id": 16,
        "name": "Bandage",
        "description": "Perban kain steril penghenti pendarahan luka tebas.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 40,
        "animationId": 45,
        "iconIndex": 185,
        "effects": [
            {"code": 22, "dataId": 6, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 40 Tamra>\n<Price Sell: 16 Tamra>"
    },
    {
        "id": 17,
        "name": "Paralyze Heal",
        "description": "Ramuan pelemas otot kaku akibat kelumpuhan dan jeratan.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 60,
        "animationId": 45,
        "iconIndex": 185,
        "effects": [
            {"code": 22, "dataId": 7, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 17, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 22, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 60 Tamra>\n<Price Sell: 24 Tamra>"
    },
    {
        "id": 18,
        "name": "Smelling Salts",
        "description": "Garam aroma tajam penyadar pikiran linglung dan kantuk.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 60,
        "animationId": 45,
        "iconIndex": 185,
        "effects": [
            {"code": 22, "dataId": 8, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 9, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 60 Tamra>\n<Price Sell: 24 Tamra>"
    },
    {
        "id": 19,
        "name": "Warm Brew",
        "description": "Seduhan rempah penghangat tubuh kaku akibat hawa beku.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 60,
        "animationId": 45,
        "iconIndex": 185,
        "effects": [
            {"code": 22, "dataId": 13, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 12, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 60 Tamra>\n<Price Sell: 24 Tamra>"
    },
    {
        "id": 20,
        "name": "Eye Drops",
        "description": "Tetes mata pembersih penglihatan dari debu dan kegelapan.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 40,
        "animationId": 45,
        "iconIndex": 185,
        "effects": [
            {"code": 22, "dataId": 14, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 40 Tamra>\n<Price Sell: 16 Tamra>"
    },
    {
        "id": 21,
        "name": "Echo Herb",
        "description": "Daun aromatik pelega pita suara penyalur pelafalan mantra.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 50,
        "animationId": 45,
        "iconIndex": 185,
        "effects": [
            {"code": 22, "dataId": 16, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 50 Tamra>\n<Price Sell: 20 Tamra>"
    },
    {
        "id": 22,
        "name": "Holy Water",
        "description": "Air suci berkah cahaya pengusir kutukan dan jeratan takut.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 100,
        "animationId": 45,
        "iconIndex": 186,
        "effects": [
            {"code": 22, "dataId": 10, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 15, "value1": 1.0, "value2": 0}
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 100 Tamra>\n<Price Sell: 40 Tamra>"
    },
    {
        "id": 23,
        "name": "Panacea",
        "description": "Ramuan mukjizat pembersih segala jenis penyakit dan kutukan.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 0,
        "price": 500,
        "animationId": 46,
        "iconIndex": 184,
        "effects": [
            {"code": 22, "dataId": s, "value1": 1.0, "value2": 0}
            for s in [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 21, 22, 23]
        ],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Status Cure>\n<Price Buy: 500 Tamra>\n<Price Sell: 200 Tamra>"
    },
    {
        "id": 24,
        "name": "Might Tonic",
        "description": "Tonik penstimulasi kekuatan otot pemukul senjata.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 1,
        "price": 150,
        "animationId": 51,
        "iconIndex": 184,
        "effects": [{"code": 21, "dataId": 26, "value1": 1.0, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Battle Buff>\n<Price Buy: 150 Tamra>\n<Price Sell: 60 Tamra>"
    },
    {
        "id": 25,
        "name": "Iron Tonic",
        "description": "Tonik pengeras daya tahan kulit menahan benturan.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 1,
        "price": 150,
        "animationId": 51,
        "iconIndex": 184,
        "effects": [{"code": 21, "dataId": 28, "value1": 1.0, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Battle Buff>\n<Price Buy: 150 Tamra>\n<Price Sell: 60 Tamra>"
    },
    {
        "id": 26,
        "name": "Mystic Tonic",
        "description": "Tonik penajam fokus akal pelipatganda daya sihir.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 1,
        "price": 150,
        "animationId": 51,
        "iconIndex": 184,
        "effects": [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Battle Buff>\n<Price Buy: 150 Tamra>\n<Price Sell: 60 Tamra>"
    },
    {
        "id": 27,
        "name": "Ward Tonic",
        "description": "Tonik pelindung aura tubuh penangkal gelombang mantra.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 1,
        "price": 150,
        "animationId": 51,
        "iconIndex": 184,
        "effects": [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Battle Buff>\n<Price Buy: 150 Tamra>\n<Price Sell: 60 Tamra>"
    },
    {
        "id": 28,
        "name": "Swift Tonic",
        "description": "Tonik pelincah derap langkah pemacu inisiatif giliran.",
        "itypeId": 1,
        "consumable": True,
        "scope": 7,
        "occasion": 1,
        "price": 180,
        "animationId": 51,
        "iconIndex": 184,
        "effects": [{"code": 21, "dataId": 34, "value1": 1.0, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Battle Buff>\n<Price Buy: 180 Tamra>\n<Price Sell: 72 Tamra>"
    },
    {
        "id": 29,
        "name": "Smoke Bomb",
        "description": "Bom asap pekat pembuat tirai pelarian taktis seketika.",
        "itypeId": 1,
        "consumable": True,
        "scope": 8,
        "occasion": 1,
        "price": 100,
        "animationId": 35,
        "iconIndex": 184,
        "effects": [{"code": 41, "dataId": 0, "value1": 0, "value2": 0}],
        "note": "<NUSV Category: Consumable>\n<NUSV Subcategory: Battle Utility>\n<Price Buy: 100 Tamra>\n<Price Sell: 40 Tamra>"
    },

    # -------------------------------------------------------------
    # CRAFTING MATERIALS (30 - 62)
    # -------------------------------------------------------------
    {
        "id": 30,
        "name": "Iron Ore",
        "description": "Bijih besi mentah dasar tempa perlengkapan pemula.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30,
        "animationId": 0,
        "iconIndex": 208,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Ore>\n<NUSV Tier: 1>\n<Price Buy: 30 Tamra>\n<Price Sell: 15 Tamra>"
    },
    {
        "id": 31,
        "name": "Steel Ingot",
        "description": "Batangan baja kokoh tempaan pandai besi kota.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 80,
        "animationId": 0,
        "iconIndex": 209,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Metal>\n<NUSV Tier: 2>\n<Price Buy: 80 Tamra>\n<Price Sell: 40 Tamra>"
    },
    {
        "id": 32,
        "name": "Silver Ore",
        "description": "Bijih perak murni bermuatan energi tolak bala.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 250,
        "animationId": 0,
        "iconIndex": 210,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Ore>\n<NUSV Tier: 3>\n<Price Buy: 250 Tamra>\n<Price Sell: 125 Tamra>"
    },
    {
        "id": 33,
        "name": "Mithril Ore",
        "description": "Bijih mithril langka berdaya tahan tinggi dan ringan.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 800,
        "animationId": 0,
        "iconIndex": 212,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Ore>\n<NUSV Tier: 4>\n<Price Buy: 800 Tamra>\n<Price Sell: 400 Tamra>"
    },
    {
        "id": 34,
        "name": "Adamantite Ore",
        "description": "Bijih logam terkeras di Nusvanir penembus batas material.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 213,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Ore>\n<NUSV Tier: 5>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 35,
        "name": "Oak Wood",
        "description": "Kayu ek kokoh untuk busur dan gagang senjata pemula.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30,
        "animationId": 0,
        "iconIndex": 224,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Wood>\n<NUSV Tier: 1>\n<Price Buy: 30 Tamra>\n<Price Sell: 15 Tamra>"
    },
    {
        "id": 36,
        "name": "Yew Wood",
        "description": "Kayu pohon yew lentur berkualitas tinggi pembidik jitu.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 80,
        "animationId": 0,
        "iconIndex": 224,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Wood>\n<NUSV Tier: 2>\n<Price Buy: 80 Tamra>\n<Price Sell: 40 Tamra>"
    },
    {
        "id": 37,
        "name": "Mahogany Wood",
        "description": "Kayu mahoni tua berurat rapat penyerap getaran sihir.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 250,
        "animationId": 0,
        "iconIndex": 224,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Wood>\n<NUSV Tier: 3>\n<Price Buy: 250 Tamra>\n<Price Sell: 125 Tamra>"
    },
    {
        "id": 38,
        "name": "Ancient Wood",
        "description": "Batang kayu purba ribuan tahun dari Hutan Astradipa.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 800,
        "animationId": 0,
        "iconIndex": 225,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Wood>\n<NUSV Tier: 4>\n<Price Buy: 800 Tamra>\n<Price Sell: 400 Tamra>"
    },
    {
        "id": 39,
        "name": "World Tree Wood",
        "description": "Ranting suci Pohon Dunia berdaya cipta kosmik agung.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 225,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Wood>\n<NUSV Tier: 5>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 40,
        "name": "Beast Hide",
        "description": "Kulit binatang liar samakan untuk pelindung ringan.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30,
        "animationId": 0,
        "iconIndex": 240,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Hide>\n<NUSV Tier: 1>\n<Price Buy: 30 Tamra>\n<Price Sell: 15 Tamra>"
    },
    {
        "id": 41,
        "name": "Tough Leather",
        "description": "Lembaran kulit tebal berminyak penahan gesekan tajam.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 80,
        "animationId": 0,
        "iconIndex": 241,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Leather>\n<NUSV Tier: 2>\n<Price Buy: 80 Tamra>\n<Price Sell: 40 Tamra>"
    },
    {
        "id": 42,
        "name": "Monster Hide",
        "description": "Kulit tebal monster liar tahan tebasan dan cuaca ekstrem.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 250,
        "animationId": 0,
        "iconIndex": 241,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Hide>\n<NUSV Tier: 3>\n<Price Buy: 250 Tamra>\n<Price Sell: 125 Tamra>"
    },
    {
        "id": 43,
        "name": "Drake Scale",
        "description": "Sisik naga muda lentur penangkal kobaran hawa api.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 800,
        "animationId": 0,
        "iconIndex": 242,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Scale>\n<NUSV Tier: 4>\n<Price Buy: 800 Tamra>\n<Price Sell: 400 Tamra>"
    },
    {
        "id": 44,
        "name": "Dragon Carapace",
        "description": "Karapas naga purba terkuat yang ulet, kokoh, dan ringan.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 242,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Carapace>\n<NUSV Tier: 5>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 45,
        "name": "Cotton Cloth",
        "description": "Kain katun sederhana penyejuk tubuh praktisi sihir pemula.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30,
        "animationId": 0,
        "iconIndex": 241,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Cloth>\n<NUSV Tier: 1>\n<Price Buy: 30 Tamra>\n<Price Sell: 15 Tamra>"
    },
    {
        "id": 46,
        "name": "Wool Cloth",
        "description": "Lembaran kain wol tebal penahan angin dan gesekan mantra.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 80,
        "animationId": 0,
        "iconIndex": 241,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Cloth>\n<NUSV Tier: 2>\n<Price Buy: 80 Tamra>\n<Price Sell: 40 Tamra>"
    },
    {
        "id": 47,
        "name": "Silk Cloth",
        "description": "Kain sutra halus penyerap dan penyalur aliran mana murni.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 250,
        "animationId": 0,
        "iconIndex": 241,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Cloth>\n<NUSV Tier: 3>\n<Price Buy: 250 Tamra>\n<Price Sell: 125 Tamra>"
    },
    {
        "id": 48,
        "name": "Spirit Silk",
        "description": "Tenunan sutra roh berpendar peredam ledakan aether.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 800,
        "animationId": 0,
        "iconIndex": 241,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Cloth>\n<NUSV Tier: 4>\n<Price Buy: 800 Tamra>\n<Price Sell: 400 Tamra>"
    },
    {
        "id": 49,
        "name": "Astral Thread",
        "description": "Benang serat bintang bersinar abadi perajut jubah agung.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 241,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Fiber>\n<NUSV Tier: 5>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 50,
        "name": "Healing Herb",
        "description": "Daun obat hijau liar berkhasiat menutup luka basah.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 20,
        "animationId": 0,
        "iconIndex": 260,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Herb>\n<Price Buy: 20 Tamra>\n<Price Sell: 10 Tamra>"
    },
    {
        "id": 51,
        "name": "Mana Grass",
        "description": "Rumput aether biru bercahaya penyerap kristal embun fajar.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30,
        "animationId": 0,
        "iconIndex": 260,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Herb>\n<Price Buy: 30 Tamra>\n<Price Sell: 15 Tamra>"
    },
    {
        "id": 52,
        "name": "Stamina Root",
        "description": "Umbi akar ginseng tanah pemacu sirkulasi energi fisik.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 25,
        "animationId": 0,
        "iconIndex": 260,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Herb>\n<Price Buy: 25 Tamra>\n<Price Sell: 12 Tamra>"
    },
    {
        "id": 53,
        "name": "Purifying Blossom",
        "description": "Kelopak bunga teratai putih penetral racun dan hawa jahat.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 40,
        "animationId": 0,
        "iconIndex": 261,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Herb>\n<Price Buy: 40 Tamra>\n<Price Sell: 20 Tamra>"
    },
    {
        "id": 54,
        "name": "Revival Flower",
        "description": "Kuncup bunga suci langka penahan lepasnya sukma jiwa.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 150,
        "animationId": 0,
        "iconIndex": 261,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Herb>\n<Price Buy: 150 Tamra>\n<Price Sell: 75 Tamra>"
    },
    {
        "id": 55,
        "name": "Fire Core",
        "description": "Kristal magma menyala penyimpan bara api berkobar.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 64,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Elemental Core>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 56,
        "name": "Water Core",
        "description": "Kristal mutiara samudra penyimpan kesejukan air murni.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 65,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Elemental Core>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 57,
        "name": "Earth Core",
        "description": "Gumpalan batu padat berbobot pemadat fondasi bumi.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 66,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Elemental Core>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 58,
        "name": "Wind Core",
        "description": "Pusaran udara mini berkecepatan tinggi peretas hambatan.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 67,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Elemental Core>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 59,
        "name": "Lightning Core",
        "description": "Inti percikan listrik bertegangan tinggi pemantik loncatan kilat.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 350,
        "animationId": 0,
        "iconIndex": 68,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Elemental Core>\n<Price Buy: 350 Tamra>\n<Price Sell: 175 Tamra>"
    },
    {
        "id": 60,
        "name": "Ice Core",
        "description": "Serpihan kristal beku abadi pembeku suhu di sekitarnya.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 350,
        "animationId": 0,
        "iconIndex": 69,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Elemental Core>\n<Price Buy: 350 Tamra>\n<Price Sell: 175 Tamra>"
    },
    {
        "id": 61,
        "name": "Light Core",
        "description": "Butiran berkah surya suci pemancar aura Sang Hyang Cahaya.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 500,
        "animationId": 0,
        "iconIndex": 70,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Elemental Core>\n<Price Buy: 500 Tamra>\n<Price Sell: 250 Tamra>"
    },
    {
        "id": 62,
        "name": "Dark Core",
        "description": "Kristal obsidian pekat penyedot partikel cahaya Kala Laksana.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 500,
        "animationId": 0,
        "iconIndex": 71,
        "effects": [],
        "note": "<NUSV Category: Material>\n<NUSV Subcategory: Elemental Core>\n<Price Buy: 500 Tamra>\n<Price Sell: 250 Tamra>"
    },

    # -------------------------------------------------------------
    # FORGE & SOCKET (63 - 87)
    # -------------------------------------------------------------
    {
        "id": 63,
        "name": "STR Crystal I",
        "description": "Kristal tempa merah penambah kekuatan pukulan senjata.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 273,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 1>\n<STR: +2>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 64,
        "name": "STR Crystal II",
        "description": "Kristal tempa merah pekat pelipatganda daya hantam fisik.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 1000,
        "animationId": 0,
        "iconIndex": 273,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 2>\n<STR: +5>\n<Price Buy: 1000 Tamra>\n<Price Sell: 500 Tamra>"
    },
    {
        "id": 65,
        "name": "STR Crystal III",
        "description": "Kristal tempa merah menyala mahakarya penguat otot petarung.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 273,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 3>\n<STR: +10>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 66,
        "name": "INT Crystal I",
        "description": "Kristal tempa biru penambah kecerdasan fokus mantra.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 274,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 1>\n<INT: +2>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 67,
        "name": "INT Crystal II",
        "description": "Kristal tempa biru pekat pelipatganda daya ledak sihir.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 1000,
        "animationId": 0,
        "iconIndex": 274,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 2>\n<INT: +5>\n<Price Buy: 1000 Tamra>\n<Price Sell: 500 Tamra>"
    },
    {
        "id": 68,
        "name": "INT Crystal III",
        "description": "Kristal tempa biru aether puncak penguasaan energi mistis.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 274,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 3>\n<INT: +10>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 69,
        "name": "DEX Crystal I",
        "description": "Kristal tempa hijau penambah akurasi dan ketangkasan.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 275,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 1>\n<DEX: +2>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 70,
        "name": "DEX Crystal II",
        "description": "Kristal tempa hijau pekat penajam bidikan celah kelemahan.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 1000,
        "animationId": 0,
        "iconIndex": 275,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 2>\n<DEX: +5>\n<Price Buy: 1000 Tamra>\n<Price Sell: 500 Tamra>"
    },
    {
        "id": 71,
        "name": "DEX Crystal III",
        "description": "Kristal tempa hijau zamrud presisi serangan mematikan.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 275,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 3>\n<DEX: +10>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 72,
        "name": "AGI Crystal I",
        "description": "Kristal tempa kuning penambah kecepatan gerak raga.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 276,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 1>\n<AGI: +2>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 73,
        "name": "AGI Crystal II",
        "description": "Kristal tempa kuning pekat pelincah derap langkah tempur.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 1000,
        "animationId": 0,
        "iconIndex": 276,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 2>\n<AGI: +5>\n<Price Buy: 1000 Tamra>\n<Price Sell: 500 Tamra>"
    },
    {
        "id": 74,
        "name": "AGI Crystal III",
        "description": "Kristal tempa kuning kilat pemacu inisiatif giliran pertama.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 276,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 3>\n<AGI: +10>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 75,
        "name": "VIT Crystal I",
        "description": "Kristal tempa cokelat penambah daya tahan tubuh.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 277,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 1>\n<VIT: +2>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 76,
        "name": "VIT Crystal II",
        "description": "Kristal tempa cokelat pekat pengeras kulit pelindung zirah.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 1000,
        "animationId": 0,
        "iconIndex": 277,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 2>\n<VIT: +5>\n<Price Buy: 1000 Tamra>\n<Price Sell: 500 Tamra>"
    },
    {
        "id": 77,
        "name": "VIT Crystal III",
        "description": "Kristal tempa granit kokoh benteng pertahanan mutlak raga.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 277,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 3>\n<VIT: +10>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 78,
        "name": "LUK Crystal I",
        "description": "Kristal tempa ungu penambah peruntungan nasib tempur.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 300,
        "animationId": 0,
        "iconIndex": 278,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 1>\n<LUK: +2>\n<Price Buy: 300 Tamra>\n<Price Sell: 150 Tamra>"
    },
    {
        "id": 79,
        "name": "LUK Crystal II",
        "description": "Kristal tempa ungu pekat pemancing serangan kritikal.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 1000,
        "animationId": 0,
        "iconIndex": 278,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 2>\n<LUK: +5>\n<Price Buy: 1000 Tamra>\n<Price Sell: 500 Tamra>"
    },
    {
        "id": 80,
        "name": "LUK Crystal III",
        "description": "Kristal tempa ungu takdir penuntun berkah keberuntungan perang.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 30000,
        "animationId": 0,
        "iconIndex": 278,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Stat Crystal>\n<NUSV Tier: 3>\n<LUK: +10>\n<Price Buy: 30000 Tamra>\n<Price Sell: 15000 Tamra>"
    },
    {
        "id": 81,
        "name": "Life Crystal",
        "description": "Kristal garnet merah penyimpan cadangan vitalitas darah.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 400,
        "animationId": 0,
        "iconIndex": 273,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Vitality Crystal>\n<Max HP: +150>\n<Price Buy: 400 Tamra>\n<Price Sell: 200 Tamra>"
    },
    {
        "id": 82,
        "name": "Mana Crystal",
        "description": "Kristal safir jernih penyimpan tampungan energi aether.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 400,
        "animationId": 0,
        "iconIndex": 274,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Vitality Crystal>\n<Max MP: +60>\n<Price Buy: 400 Tamra>\n<Price Sell: 200 Tamra>"
    },
    {
        "id": 83,
        "name": "Stamina Crystal",
        "description": "Kristal topaz emas penyimpan cadangan stamina petualang.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 400,
        "animationId": 0,
        "iconIndex": 276,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Vitality Crystal>\n<Max SP: +30>\n<Price Buy: 400 Tamra>\n<Price Sell: 200 Tamra>"
    },
    {
        "id": 84,
        "name": "Enhance Stone",
        "description": "Batu tempa mineral dasar peningkat ketajaman dan kepadatan zirah.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 200,
        "animationId": 0,
        "iconIndex": 208,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Enhance Stone>\n<Upgrade: +1 to +3>\n<Price Buy: 200 Tamra>\n<Price Sell: 100 Tamra>"
    },
    {
        "id": 85,
        "name": "Great Enhance Stone",
        "description": "Batu tempa mineral murni peningkat kualitas perlengkapan perwira.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 1000,
        "animationId": 0,
        "iconIndex": 209,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Enhance Stone>\n<Upgrade: +4 to +6>\n<Price Buy: 1000 Tamra>\n<Price Sell: 500 Tamra>"
    },
    {
        "id": 86,
        "name": "Flawless Enhance Stone",
        "description": "Batu tempa mineral sempurna pengangkat potensi pusaka.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 50000,
        "animationId": 0,
        "iconIndex": 213,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Enhance Stone>\n<Upgrade: +7 to +10>\n<Price Buy: 50000 Tamra>\n<Price Sell: 25000 Tamra>"
    },
    {
        "id": 87,
        "name": "Socket Chisel",
        "description": "Pahat baja intan khusus pelubang soket kristal pada perlengkapan.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 200,
        "animationId": 0,
        "iconIndex": 208,
        "effects": [],
        "note": "<NUSV Category: Forge>\n<NUSV Subcategory: Tool>\n<Unlock: 1 Socket>\n<Price Buy: 200 Tamra>\n<Price Sell: 100 Tamra>"
    },

    # -------------------------------------------------------------
    # VALUABLES (88 - 97)
    # -------------------------------------------------------------
    {
        "id": 88,
        "name": "Copper Nugget",
        "description": "Gumpalan tembaga murni hasil galian tambang petualang.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 25,
        "animationId": 0,
        "iconIndex": 208,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Trade Ore>\n<Price Sell: 25 Tamra>"
    },
    {
        "id": 89,
        "name": "Silver Nugget",
        "description": "Bongkahan bijih perak alami hasil rampasan monster gua.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 100,
        "animationId": 0,
        "iconIndex": 210,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Trade Ore>\n<Price Sell: 100 Tamra>"
    },
    {
        "id": 90,
        "name": "Silver Bar",
        "description": "Batangan perak tempaan resmi cap perbendaharaan Mandala.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 500,
        "animationId": 0,
        "iconIndex": 210,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Bullion>\n<Price Sell: 500 Tamra>"
    },
    {
        "id": 91,
        "name": "Gold Nugget",
        "description": "Bongkahan emas murni buruan penambang Pegunungan Arkananta.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 10000,
        "animationId": 0,
        "iconIndex": 211,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Trade Ore>\n<Price Sell: 10000 Tamra>"
    },
    {
        "id": 92,
        "name": "Gold Bar",
        "description": "Batangan emas murni berstempel resmi kas kerajaan agung.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 50000,
        "animationId": 0,
        "iconIndex": 211,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Bullion>\n<Price Sell: 50000 Tamra>"
    },
    {
        "id": 93,
        "name": "Ruby",
        "description": "Permata merah delima berkilau lambang keberanian ksatria.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 200,
        "animationId": 0,
        "iconIndex": 273,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Gemstone>\n<Price Sell: 200 Tamra>"
    },
    {
        "id": 94,
        "name": "Sapphire",
        "description": "Permata safir biru laut dalam penyimpan ketenangan batin.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 200,
        "animationId": 0,
        "iconIndex": 274,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Gemstone>\n<Price Sell: 200 Tamra>"
    },
    {
        "id": 95,
        "name": "Emerald",
        "description": "Permata zamrud hijau sejuk titisan intisari rimba raya.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 200,
        "animationId": 0,
        "iconIndex": 275,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Gemstone>\n<Price Sell: 200 Tamra>"
    },
    {
        "id": 96,
        "name": "Diamond",
        "description": "Berlian intan murni tanpa cacat berkilau abadi bernilai tinggi.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 20000,
        "animationId": 0,
        "iconIndex": 272,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Gemstone>\n<Price Sell: 20000 Tamra>"
    },
    {
        "id": 97,
        "name": "Ancient Dragon Crest",
        "description": "Fosil lambang naga purba buruan utama saudagar kaya raya.",
        "itypeId": 1,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 100000,
        "animationId": 0,
        "iconIndex": 281,
        "effects": [],
        "note": "<NUSV Category: Valuable>\n<NUSV Subcategory: Relic>\n<Price Sell: 100000 Tamra>"
    },

    # -------------------------------------------------------------
    # KEY ITEMS (98 - 109)
    # -------------------------------------------------------------
    {
        "id": 98,
        "name": "Covenant of Asmodea",
        "description": "Pakta darah terikat dengan Komandan Iblis Hawa Nafsu.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 188,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Demon Covenant>\n<Class Support: Necromancer>\n<Unsellable>"
    },
    {
        "id": 99,
        "name": "Covenant of Beelzebub",
        "description": "Pakta darah terikat dengan Komandan Iblis Kerakusan.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 188,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Demon Covenant>\n<Class Support: Necromancer>\n<Unsellable>"
    },
    {
        "id": 100,
        "name": "Covenant of Belphegor",
        "description": "Pakta darah terikat dengan Komandan Iblis Kemalasan.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 188,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Demon Covenant>\n<Class Support: Necromancer>\n<Unsellable>"
    },
    {
        "id": 101,
        "name": "Covenant of Leviathanus",
        "description": "Pakta darah terikat dengan Komandan Iblis Kecemburuan.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 188,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Demon Covenant>\n<Class Support: Necromancer>\n<Unsellable>"
    },
    {
        "id": 102,
        "name": "Covenant of Luciferus",
        "description": "Pakta darah terikat dengan Komandan Iblis Keangkuhan.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 188,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Demon Covenant>\n<Class Support: Necromancer>\n<Unsellable>"
    },
    {
        "id": 103,
        "name": "Covenant of Mamon",
        "description": "Pakta darah terikat dengan Komandan Iblis Ketamakan.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 188,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Demon Covenant>\n<Class Support: Necromancer>\n<Unsellable>"
    },
    {
        "id": 104,
        "name": "Covenant of Vraka",
        "description": "Pakta darah terikat dengan Komandan Iblis Kemurkaan.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 188,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Demon Covenant>\n<Class Support: Necromancer>\n<Unsellable>"
    },
    {
        "id": 105,
        "name": "Sangrahal's Covenant",
        "description": "Kontrak terlarang bertinta darah Sangrahal.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 188,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Demon Covenant>\n<Class Support: Necromancer>\n<Unsellable>"
    },
    {
        "id": 106,
        "name": "Adventurer Badge",
        "description": "Lencana perunggu lambang neraca resmi Gilda Arthapasa.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 281,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Quest Item>\n<Unsellable>"
    },
    {
        "id": 107,
        "name": "Dungeon Skeleton Key",
        "description": "Kunci kuno pembuka gerbang reruntuhan tersembunyi.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 280,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Key>\n<Unsellable>"
    },
    {
        "id": 108,
        "name": "World Map Codex",
        "description": "Gulungan peta kulit tebal pemuat wilayah 11 region.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 282,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Map>\n<Unsellable>"
    },
    {
        "id": 109,
        "name": "Memory Shard",
        "description": "Serpihan kristal kenangan berisi riwayat masa silam.",
        "itypeId": 2,
        "consumable": False,
        "scope": 0,
        "occasion": 3,
        "price": 0,
        "animationId": 0,
        "iconIndex": 272,
        "effects": [],
        "note": "<NUSV Category: Key Item>\n<NUSV Subcategory: Story Relic>\n<Unsellable>"
    }
]

# Standard MV item base template
def create_base_item(item_id, item_dict):
    return {
        "id": item_id,
        "animationId": item_dict.get("animationId", 0),
        "consumable": item_dict.get("consumable", True),
        "damage": {
            "critical": False,
            "elementId": 0,
            "formula": "0",
            "type": 0,
            "variance": 20
        },
        "description": item_dict.get("description", ""),
        "effects": item_dict.get("effects", []),
        "hitType": 0,
        "iconIndex": item_dict.get("iconIndex", 0),
        "itypeId": item_dict.get("itypeId", 1),
        "name": item_dict.get("name", ""),
        "note": item_dict.get("note", ""),
        "occasion": item_dict.get("occasion", 0),
        "price": item_dict.get("price", 0),
        "repeats": 1,
        "scope": item_dict.get("scope", 7),
        "speed": 0,
        "successRate": 100,
        "tpGain": 0
    }

# Build new items array (586 elements: 0 is null, 1..109 active, 110..399 null, 400..585 preserved)
new_items = [None] # 0 is null

for item_dict in items_catalog:
    new_items.append(create_base_item(item_dict["id"], item_dict))

print(f"[Items] Generated 1..109 items ({len(new_items)-1} items)")

# Pad 110..399 with empty item objects
while len(new_items) < 400:
    new_items.append(create_base_item(len(new_items), {}))

# Append preserved scrolls and grimoires (#400..#585)
for i in range(400, len(existing_items)):
    new_items.append(existing_items[i])

print(f"[Items] Total items in array: {len(new_items)} (Preserved {len(existing_items) - 400} scrolls & grimoires)")

# Save new Items.json in Game Project
with open(DATA_DIR / "Items.json", "w", encoding="utf-8") as f:
    json.dump(new_items, f, indent=2, ensure_ascii=False)
print(f"[Success] Saved {DATA_DIR / 'Items.json'}")

# Mirror to standalone project if exists
if MIRROR_PROJECT.exists():
    mirror_data_dir = MIRROR_PROJECT / "data"
    mirror_data_dir.mkdir(parents=True, exist_ok=True)
    with open(mirror_data_dir / "Items.json", "w", encoding="utf-8") as f:
        json.dump(new_items, f, indent=2, ensure_ascii=False)
    print(f"[Success] Mirrored to {mirror_data_dir / 'Items.json'}")

# Update Enemies.json drops to map to valid items
# Map old items to new material/valuable items
item_drop_map = {
    # Bones, Fangs, Hides -> Beast Hide (40) or Tough Leather (41) or Copper Nugget (88)
    99: 40,   # Beast Bone -> Beast Hide
    100: 40,  # Beast Fang -> Beast Hide
    60: 40,   # Deer Hide -> Beast Hide
    62: 41,   # Lycan Hide -> Tough Leather
    63: 41,   # Ahool Hide -> Tough Leather
    101: 41,  # Jenggala Claw -> Tough Leather
    102: 41,  # Arkananta Horn -> Tough Leather
    104: 42,  # Butoraksa Bone -> Monster Hide
    105: 43,  # Mithril Dragon Fang -> Drake Scale
    106: 43,  # Mithril Dragon Claw -> Drake Scale
    110: 43,  # Garuda Storm Feather -> Drake Scale
    111: 43,  # Garuda Golden Scale -> Drake Scale
    112: 43,  # Storm Wyvern Fang -> Drake Scale
    303: 43,  # Eclipse Feather -> Drake Scale

    # Stones, Ores, Metals -> Iron Ore (30), Steel Ingot (31), Silver Ore (32), Mithril Ore (33), Adamantite Ore (34)
    28: 32,   # Silver -> Silver Ore
    31: 34,   # Adamantine -> Adamantite Ore
    32: 33,   # Orichalcum -> Mithril Ore
    35: 35,   # Wood -> Oak Wood
    52: 30,   # Obsidian -> Iron Ore
    55: 31,   # Spirit Stone -> Steel Ingot
    58: 33,   # Thalantira Primordial Stone -> Mithril Ore

    # Silks & Threads -> Cotton Cloth (45), Wool Cloth (46), Silk Cloth (47), Spirit Silk (48), Astral Thread (49)
    90: 48,   # Wight Shroud -> Spirit Silk
    93: 47,   # Astradipa Silk -> Silk Cloth
    96: 48,   # Spirit Thread -> Spirit Silk
    97: 49,   # Prabha Thread -> Astral Thread
    98: 49,   # Voidweave -> Astral Thread

    # Crystals & Essences -> Elemental Cores (55..62) & Valuables (88..97)
    74: 56,   # Clear Crystal -> Water Core
    76: 55,   # Pyrowisp Crystal -> Fire Core
    80: 56,   # Mana Crystal -> Water Core
    82: 57,   # Mahasvara Crystal -> Earth Core
    83: 61,   # Prabha Crystal -> Light Core
    84: 62,   # Kala Crystal -> Dark Core
    85: 61,   # Astral Crystal -> Light Core
    86: 56,   # Primordial Crystal -> Water Core
    87: 62,   # Void Crystal -> Dark Core
    282: 89,  # Spirit Dust -> Silver Nugget
    283: 55,  # Wisp Core -> Fire Core
}

with open(DATA_DIR / "Enemies.json", "r", encoding="utf-8") as f:
    enemies = json.load(f)

updated_drops = 0
for e in enemies:
    if not e: continue
    for d in e.get("dropItems", []):
        if d.get("kind") == 1: # Item drop
            did = d.get("dataId")
            if did in item_drop_map:
                d["dataId"] = item_drop_map[did]
                updated_drops += 1
            elif did > 109 and did < 400:
                d["dataId"] = 88 # Default to Copper Nugget
                updated_drops += 1

with open(DATA_DIR / "Enemies.json", "w", encoding="utf-8") as f:
    json.dump(enemies, f, indent=2, ensure_ascii=False)
print(f"[Enemies] Updated {updated_drops} enemy drop items to match new catalog.")

if MIRROR_PROJECT.exists():
    with open(MIRROR_PROJECT / "data/Enemies.json", "w", encoding="utf-8") as f:
        json.dump(enemies, f, indent=2, ensure_ascii=False)
    print(f"[Success] Mirrored Enemies.json to mirror project.")

print("[Done] Database rebuild completed successfully.")

