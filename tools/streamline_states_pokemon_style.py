#!/usr/bin/env python3
import json
import os

PATHS = [
    "Game Project/Tales of The Dark Time/data/",
    "/mnt/DC9EA2C29EA29494/Project/Tales of The Dark Time/Tales of The Dark Time/data/"
]

def build_streamlined_states(existing_states):
    new_states = [None] * 276

    def empty_state(sid):
        return {
            "id": sid,
            "autoRemovalTiming": 0,
            "chanceByDamage": 100,
            "iconIndex": 0,
            "maxTurns": 1,
            "message1": "",
            "message2": "",
            "message3": "",
            "message4": "",
            "messageType": 1,
            "minTurns": 1,
            "motion": 0,
            "name": "",
            "note": "",
            "overlay": 0,
            "priority": 50,
            "removeAtBattleEnd": True,
            "removeByDamage": False,
            "removeByRestriction": False,
            "removeByWalking": False,
            "restriction": 0,
            "stepsToRemove": 100,
            "traits": []
        }

    # Initialize all with empty_state
    for i in range(1, 276):
        new_states[i] = empty_state(i)

    # 1. Canonical Status Ailments (IDs 1-20)
    canonical = {
        1: {
            "name": "Death", "iconIndex": 1, "priority": 100, "restriction": 4,
            "autoRemovalTiming": 0, "minTurns": 1, "maxTurns": 1, "removeAtBattleEnd": False,
            "message1": " telah tewas!", "traits": [{"code": 23, "dataId": 9, "value": 0}],
            "note": "State #1 will be automatically added when HP reaches 0."
        },
        2: {
            "name": "Defend", "iconIndex": 81, "priority": 0, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 1, "maxTurns": 1,
            "message1": " mengambil posisi bertahan!", "traits": [{"code": 62, "dataId": 1, "value": 0}],
            "note": "Aksi bertahan (Guard). Mengurangi damage yang diterima."
        },
        3: {
            "name": "[Reserved]", "iconIndex": 0, "priority": 50, "restriction": 0,
            "autoRemovalTiming": 0, "minTurns": 1, "maxTurns": 1, "traits": [],
            "note": "Slot cadangan sistem."
        },
        4: {
            "name": "Poison", "iconIndex": 2, "priority": 60, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3, "overlay": 1,
            "message1": " terkena racun mematikan!", "message2": " menderita racun!", "message4": " sembuh dari racun!",
            "traits": [{"code": 22, "dataId": 7, "value": -0.05}],
            "note": "<HRG Plus: -5%>\nRacun murni: Mengurangi 5% Max HP setiap turn selama 3 turn."
        },
        5: {
            "name": "Burn", "iconIndex": 64, "priority": 60, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " terbakar kobaran api!", "message2": " menderita luka bakar!", "message4": " api telah padam!",
            "traits": [{"code": 22, "dataId": 7, "value": -0.04}, {"code": 21, "dataId": 2, "value": 0.80}],
            "note": "<HRG Plus: -4%>\nLuka bakar api: Mengurangi 4% Max HP setiap turn dan ATK fisik -20% selama 3 turn."
        },
        6: {
            "name": "Bleed", "iconIndex": 11, "priority": 60, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " mengalami pendarahan hebat!", "message2": " darah terus mengucur!", "message4": " pendarahan berhenti!",
            "traits": [{"code": 22, "dataId": 7, "value": -0.04}],
            "note": "<HRG Plus: -4%>\nPendarahan akibat luka sabetan: Mengurangi 4% Max HP setiap turn selama 3 turn."
        },
        7: {
            "name": "Paralyze", "iconIndex": 9, "priority": 80, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " tubuhnya lumpuh tersengat!", "message2": " tersengat kelumpuhan!", "message4": " pulih dari kelumpuhan!",
            "traits": [{"code": 21, "dataId": 6, "value": 0.50}, {"code": 22, "dataId": 1, "value": -0.20}],
            "note": "<Custom Action Start Effect>\nif (Math.random() < 0.25) {\n  user.clearActions();\n  var msg = user.name() + ' lumpuh dan tidak dapat bergerak!';\n  $gameMessage.add(msg);\n}\n</Custom Action Start Effect>\nKelumpuhan otot & saraf: Kecepatan (AGI) -50%, Evasion -20%, dan chance 25% gagal bertindak per aksi."
        },
        8: {
            "name": "Sleep", "iconIndex": 8, "priority": 90, "restriction": 4,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 3, "removeByDamage": True, "chanceByDamage": 100,
            "message1": " tertidur lelap!", "message2": " masih tertidur nyenyak...", "message4": " terbangun dari tidur!",
            "traits": [{"code": 22, "dataId": 1, "value": -1.0}],
            "note": "Tertidur pulas: Tidak dapat bertindak dan Evasion 0. Bangun seketika saat menerima kerusakan."
        },
        9: {
            "name": "Confuse", "iconIndex": 6, "priority": 75, "restriction": 1,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 3, "removeByDamage": True, "chanceByDamage": 50,
            "message1": " menjadi bingung dan hilang kendali!", "message4": " kembali sadar!",
            "traits": [],
            "note": "Kebingungan pikiran: Menyerang kawan atau lawan secara acak selama 2-3 turn. Chance 50% pulih saat kena pukul."
        },
        10: {
            "name": "Curse", "iconIndex": 10, "priority": 55, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " terkutuk oleh aura kegelapan!", "message4": " kutukan terangkat!",
            "traits": [
                {"code": 22, "dataId": 8, "value": -1.0},
                {"code": 22, "dataId": 9, "value": -1.0},
                {"code": 23, "dataId": 6, "value": 1.20},
                {"code": 23, "dataId": 7, "value": 1.20}
            ],
            "note": "Kutukan jurang: Menyegel regenerasi MP & SP dan meningkatkan kerusakan yang diterima sebesar 20% selama 3 turn."
        },
        11: {
            "name": "Stun", "iconIndex": 22, "priority": 90, "restriction": 4,
            "autoRemovalTiming": 2, "minTurns": 1, "maxTurns": 1,
            "message1": " pingsan tersentak pusing!", "message4": " sadar kembali!",
            "traits": [{"code": 22, "dataId": 1, "value": -0.50}],
            "note": "Tersentak / Pusing (Stun): Kehilangan giliran bertindak selama tepat 1 turn."
        },
        12: {
            "name": "Slow", "iconIndex": 65, "priority": 55, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " gerakannya melambat!", "message4": " kecepatannya kembali normal!",
            "traits": [{"code": 21, "dataId": 6, "value": 0.65}, {"code": 22, "dataId": 1, "value": -0.15}],
            "note": "Perlambatan gerak (Slow): Kecepatan (AGI) -35% dan Evasion -15% selama 3 turn."
        },
        13: {
            "name": "Freeze", "iconIndex": 65, "priority": 85, "restriction": 4,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2, "removeByDamage": True, "chanceByDamage": 50,
            "message1": " membeku menjadi kristal es!", "message4": " kristal es mencair!",
            "traits": [{"code": 11, "dataId": 2, "value": 1.50}],
            "note": "Membeku es (Freeze): Lumpuh total tidak dapat bertindak, rentan terhadap serangan Api (+50% Fire Damage). Cair saat kena pukul 50%."
        },
        14: {
            "name": "Blind", "iconIndex": 3, "priority": 60, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " pandangannya dibutakan!", "message4": " penglihatannya kembali jernih!",
            "traits": [{"code": 22, "dataId": 0, "value": -0.50}],
            "note": "<HIT Plus: -50%>\nKebutaan mata (Blind): Mengurangi Akurasi Serangan (HIT) sebesar 50% selama 3 turn."
        },
        15: {
            "name": "Fear", "iconIndex": 82, "priority": 60, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2,
            "message1": " gemetar dicekam ketakutan!", "message4": " keberaniannya bangkit kembali!",
            "traits": [{"code": 21, "dataId": 3, "value": 0.80}, {"code": 21, "dataId": 6, "value": 0.80}],
            "note": "Ketakutan mental (Fear): Mengurangi DEF -20% dan AGI -20% selama 2 turn."
        },
        16: {
            "name": "Silence", "iconIndex": 4, "priority": 70, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " suaranya dibungkam sunyi!", "message4": " suaranya terdengar kembali!",
            "traits": [{"code": 42, "dataId": 1, "value": 0}, {"code": 42, "dataId": 2, "value": 0}],
            "note": "Pembungkaman mantra (Silence): Menyegel pelafalan sihir (Magic Skills) selama 3 turn."
        },
        17: {
            "name": "Root", "iconIndex": 69, "priority": 55, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2,
            "message1": " kakinya terikat ke tanah!", "message4": " ikatannya terlepas!",
            "traits": [{"code": 22, "dataId": 1, "value": -1.0}, {"code": 21, "dataId": 6, "value": 0.50}],
            "note": "Jeratan akar/tanah (Root): Tidak dapat menghindar (EVA 0%) dan Kecepatan (AGI) -50% selama 2 turn."
        },
        18: {
            "name": "Vulnerable", "iconIndex": 77, "priority": 50, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2,
            "message1": " titik lemahnya terbongkar rentan!", "message4": " pertahanannya pulih!",
            "traits": [{"code": 23, "dataId": 6, "value": 1.25}, {"code": 23, "dataId": 7, "value": 1.25}],
            "note": "Kerentanan zirah (Vulnerable): Menerima bonus kerusakan fisik dan sihir +25% selama 2 turn."
        },
        19: {
            "name": "Haste", "iconIndex": 46, "priority": 50, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " diselimuti percepatan waktu Haste!", "message4": " efek Haste berakhir!",
            "traits": [{"code": 21, "dataId": 6, "value": 1.40}],
            "note": "Percepatan waktu (Haste): Meningkatkan Kecepatan Aksi (AGI) sebesar +40% selama 3 turn."
        },
        20: {
            "name": "Taunt", "iconIndex": 5, "priority": 70, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2,
            "message1": " memprovokasi musuh untuk menyerangnya!", "message4": " provokasi reda!",
            "traits": [{"code": 23, "dataId": 0, "value": 10.0}],
            "note": "Provokasi tempur (Taunt): Memusatkan serangan seluruh musuh kepada pengguna (TGR 1000%) selama 2 turn."
        }
    }

    # 2. Tactical & Elemental Markers (IDs 21-25)
    tactical = {
        21: {
            "name": "Soaked", "iconIndex": 68, "priority": 50, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " basah kuyup tersiram air!", "message4": " tubuhnya kembali kering!",
            "traits": [{"code": 11, "dataId": 2, "value": 0.50}, {"code": 11, "dataId": 6, "value": 1.50}],
            "note": "Kondisi basah kuyup: Damage Api -50%, namun menerima +50% Damage Petir selama 3 turn."
        },
        22: {
            "name": "Shock", "iconIndex": 66, "priority": 55, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2,
            "message1": " tersetrum listrik statis!", "message4": " muatan listrik statis lenyap!",
            "traits": [{"code": 21, "dataId": 6, "value": 0.80}, {"code": 23, "dataId": 6, "value": 1.20}],
            "note": "Kondisi tersetrum: Kecepatan -20% dan menerima kerusakan fisik +20% selama 2 turn."
        },
        23: {
            "name": "Petrify", "iconIndex": 81, "priority": 95, "restriction": 4,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2,
            "message1": " membatu menjadi patung granit!", "message4": " kutukan batu hancur!",
            "traits": [{"code": 21, "dataId": 3, "value": 2.0}, {"code": 21, "dataId": 5, "value": 2.0}],
            "note": "Membatu total (Petrify): Lumpuh total tidak dapat beraksi, namun DEF & MDF berlipat 200% selama 2 turn."
        },
        24: {
            "name": "Float", "iconIndex": 82, "priority": 50, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " melayang di udara!", "message4": " mendarat kembali ke tanah!",
            "traits": [{"code": 11, "dataId": 4, "value": 0.0}],
            "note": "Melayang (Float): Kebal terhadap seluruh serangan berelemen Tanah (Earth / Quake) selama 3 turn."
        },
        25: {
            "name": "Marked", "iconIndex": 77, "priority": 50, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " ditandai sebagai target buruan!", "message4": " tanda buruan memudar!",
            "traits": [{"code": 22, "dataId": 1, "value": -0.20}, {"code": 22, "dataId": 3, "value": -0.20}],
            "note": "Ditandai (Marked): Evasion -20% dan peluang terkena serangan Critical musuh meningkat +20% selama 3 turn."
        }
    }

    # 3. Universal Stat Modifiers (Buff & Debuff Stages ala Pokémon: IDs 30-41)
    stat_stages = {
        30: {
            "name": "ATK Up", "iconIndex": 76, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " merasakan lonjakan kekuatan fisik!", "message4": " dorongan kekuatan fisik mereda!",
            "traits": [{"code": 21, "dataId": 2, "value": 1.25}],
            "note": "Tahap Serangan Naik (+1): Meningkatkan Serangan Fisik (ATK) +25% selama 3 turn."
        },
        31: {
            "name": "ATK Down", "iconIndex": 76, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " daya serang fisiknya melemah tertekan!", "message4": " daya serang fisiknya pulih!",
            "traits": [{"code": 21, "dataId": 2, "value": 0.75}],
            "note": "Tahap Serangan Turun (-1): Mengurangi Serangan Fisik (ATK) -25% selama 3 turn."
        },
        32: {
            "name": "DEF Up", "iconIndex": 81, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " mengeraskan pertahanan fisiknya!", "message4": " zirah pertahanan fisiknya mereda!",
            "traits": [{"code": 21, "dataId": 3, "value": 1.30}],
            "note": "Tahap Pertahanan Naik (+1): Meningkatkan Pertahanan Fisik (DEF) +30% selama 3 turn."
        },
        33: {
            "name": "DEF Down", "iconIndex": 81, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " pertahanan fisiknya rapuh terkikis!", "message4": " pertahanan fisiknya kembali normal!",
            "traits": [{"code": 21, "dataId": 3, "value": 0.70}],
            "note": "Tahap Pertahanan Turun (-1): Mengurangi Pertahanan Fisik (DEF) -30% selama 3 turn."
        },
        34: {
            "name": "MAT Up", "iconIndex": 64, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " energi daya sihirnya melonjak!", "message4": " lonjakan energi sihir mereda!",
            "traits": [{"code": 21, "dataId": 4, "value": 1.25}],
            "note": "Tahap Sihir Naik (+1): Meningkatkan Serangan Sihir (MAT) +25% selama 3 turn."
        },
        35: {
            "name": "MAT Down", "iconIndex": 64, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " pancaran sihirnya terhambat!", "message4": " pancaran sihirnya kembali normal!",
            "traits": [{"code": 21, "dataId": 4, "value": 0.75}],
            "note": "Tahap Sihir Turun (-1): Mengurangi Serangan Sihir (MAT) -25% selama 3 turn."
        },
        36: {
            "name": "MDF Up", "iconIndex": 72, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " memperkuat perisai sihirnya!", "message4": " perisai sihirnya mereda!",
            "traits": [{"code": 21, "dataId": 5, "value": 1.30}],
            "note": "Tahap Pertahanan Sihir Naik (+1): Meningkatkan Pertahanan Sihir (MDF) +30% selama 3 turn."
        },
        37: {
            "name": "MDF Down", "iconIndex": 72, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " benteng sihirnya terkikis rapuh!", "message4": " benteng sihirnya pulih!",
            "traits": [{"code": 21, "dataId": 5, "value": 0.70}],
            "note": "Tahap Pertahanan Sihir Turun (-1): Mengurangi Pertahanan Sihir (MDF) -30% selama 3 turn."
        },
        38: {
            "name": "Speed Up", "iconIndex": 82, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " bergerak lebih gesit dan berkecepatan tinggi!", "message4": " kecepatannya kembali normal!",
            "traits": [{"code": 21, "dataId": 6, "value": 1.35}],
            "note": "Tahap Kecepatan Naik (+1): Meningkatkan Kecepatan Aksi (AGI) +35% selama 3 turn."
        },
        39: {
            "name": "Critical Focus", "iconIndex": 76, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " memusatkan konsentrasi mengincar titik vital!", "message4": " fokus serangannya mereda!",
            "traits": [{"code": 22, "dataId": 2, "value": 0.30}],
            "note": "Fokus Kritikal: Meningkatkan Peluang Serangan Kritikal (CRI) +30% selama 3 turn."
        },
        40: {
            "name": "Evasion Up", "iconIndex": 82, "priority": 45, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " bergerak lincah bersiap mengelak!", "message4": " refleks elakannya kembali biasa!",
            "traits": [{"code": 22, "dataId": 1, "value": 0.25}],
            "note": "Refleks Elakan: Meningkatkan Peluang Menghindar (EVA) +25% selama 3 turn."
        },
        41: {
            "name": "Barrier", "iconIndex": 72, "priority": 50, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " diselimuti oleh barier pelindung!", "message4": " barier pelindung pecah memudar!",
            "traits": [{"code": 23, "dataId": 6, "value": 0.70}, {"code": 23, "dataId": 7, "value": 0.70}],
            "note": "Barier Pelindung: Mengurangi seluruh kerusakan fisik dan sihir yang diterima sebesar 30% selama 3 turn."
        }
    }

    # 4. Special Battle Modes & Stances (IDs 50-56)
    battle_modes = {
        50: {
            "name": "Berserk Mode", "iconIndex": 76, "priority": 65, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " memasuki amarah buas membakar darah!", "message4": " amarah membara reda!",
            "traits": [
                {"code": 21, "dataId": 2, "value": 1.50},
                {"code": 21, "dataId": 3, "value": 0.75},
                {"code": 22, "dataId": 7, "value": -0.05}
            ],
            "note": "Mode Amarah Membara (Berserker Frenzy): Serangan Fisik ATK +50%, Pertahanan DEF -25%, menguras 5% HP per turn."
        },
        51: {
            "name": "Dragon Stance", "iconIndex": 76, "priority": 65, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " memasang kuda-kuda naga langit!", "message4": " kuda-kuda naga dilepas!",
            "traits": [
                {"code": 21, "dataId": 2, "value": 1.25},
                {"code": 21, "dataId": 6, "value": 1.20},
                {"code": 22, "dataId": 6, "value": 0.30}
            ],
            "note": "Kuda-kuda Naga (Dragoon Stance): ATK +25%, AGI +20%, dan Peluang Serangan Balik (Counter) +30%."
        },
        52: {
            "name": "Shadow Mode", "iconIndex": 82, "priority": 65, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2,
            "message1": " membaur ke dalam bayangan sunyi!", "message4": " muncul kembali dari bayangan!",
            "traits": [
                {"code": 23, "dataId": 0, "value": 0.05},
                {"code": 22, "dataId": 1, "value": 0.60},
                {"code": 22, "dataId": 2, "value": 0.50}
            ],
            "note": "Mode Sembunyi Bayangan (Stealth): Tidak dapat ditarget langsung oleh musuh (TGR 5%), Evasion +60%, dan serangan berikutnya garansi Critical (+50% CRI)."
        },
        53: {
            "name": "Avatar of Guardian", "iconIndex": 81, "priority": 70, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " bermanifestasi menjadi Penjaga Suci Tak Tergoyahkan!", "message4": " wujud Penjaga Suci mereda!",
            "traits": [
                {"code": 21, "dataId": 3, "value": 1.50},
                {"code": 21, "dataId": 5, "value": 1.50},
                {"code": 23, "dataId": 0, "value": 10.0},
                {"code": 23, "dataId": 1, "value": 1.50}
            ],
            "note": "Manifestasi Benteng Suci (Avatar of Guardian): Mengunci seluruh target musuh (Taunt), Pertahanan DEF +50%, Pertahanan Sihir MDF +50%, Efisiensi Bertahan +50%."
        },
        54: {
            "name": "State of Nirvana", "iconIndex": 72, "priority": 70, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " mencapai pencerahan Kondisi Nirwana!", "message4": " kesadaran nirwana kembali normal!",
            "traits": [
                {"code": 32, "dataId": 4, "value": 0.0}, {"code": 32, "dataId": 5, "value": 0.0},
                {"code": 32, "dataId": 6, "value": 0.0}, {"code": 32, "dataId": 7, "value": 0.0},
                {"code": 32, "dataId": 8, "value": 0.0}, {"code": 32, "dataId": 9, "value": 0.0},
                {"code": 32, "dataId": 10, "value": 0.0}, {"code": 32, "dataId": 11, "value": 0.0},
                {"code": 32, "dataId": 12, "value": 0.0}, {"code": 32, "dataId": 13, "value": 0.0},
                {"code": 32, "dataId": 14, "value": 0.0}, {"code": 32, "dataId": 15, "value": 0.0},
                {"code": 32, "dataId": 16, "value": 0.0}, {"code": 32, "dataId": 17, "value": 0.0},
                {"code": 32, "dataId": 18, "value": 0.0},
                {"code": 22, "dataId": 9, "value": 0.10},
                {"code": 21, "dataId": 5, "value": 1.30}
            ],
            "note": "Pencerahan Batin (State of Nirvana): Kebal total 100% terhadap seluruh status abnormal & debuff, memulihkan 10% SP tiap turn, MDF +30%."
        },
        55: {
            "name": "Chi Hyper-Burst", "iconIndex": 76, "priority": 65, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 2, "maxTurns": 2,
            "message1": " meledakkan lonjakan energi Chi batin!", "message4": " lonjakan energi Chi reda!",
            "traits": [
                {"code": 32, "dataId": 31, "value": 0.0}, {"code": 32, "dataId": 33, "value": 0.0},
                {"code": 32, "dataId": 35, "value": 0.0}, {"code": 32, "dataId": 37, "value": 0.0},
                {"code": 21, "dataId": 2, "value": 1.25},
                {"code": 21, "dataId": 4, "value": 1.25},
                {"code": 22, "dataId": 9, "value": 0.08}
            ],
            "note": "Lonjakan Chi Batin (Chi Hyper-Burst): Imun terhadap penurunan stat debuff, ATK & MAT +25%, memulihkan 8% SP tiap turn."
        },
        56: {
            "name": "Ancestral Protection", "iconIndex": 72, "priority": 65, "restriction": 0,
            "autoRemovalTiming": 2, "minTurns": 3, "maxTurns": 3,
            "message1": " dinaungi perlindungan arwah leluhur!", "message4": " naungan leluhur memudar!",
            "traits": [
                {"code": 23, "dataId": 6, "value": 0.80},
                {"code": 23, "dataId": 7, "value": 0.80}
            ],
            "note": "Perlindungan Arwah Leluhur: Mengurangi kerusakan yang diterima sebesar 20% dan bertahan dari 1 serangan mematikan."
        }
    }

    # 5. Universal Passives (IDs 60-62)
    univ_passives = {
        60: {
            "name": "Pasif: Iron Skin", "iconIndex": 81, "priority": 10, "restriction": 0,
            "autoRemovalTiming": 0, "minTurns": 1, "maxTurns": 1, "removeAtBattleEnd": False,
            "traits": [{"code": 21, "dataId": 3, "value": 1.10}],
            "note": "<Passive State>\nPasif zirah besi: Meningkatkan Pertahanan Fisik (DEF) sebesar 10% permanen."
        },
        61: {
            "name": "Pasif: Mind Focus", "iconIndex": 64, "priority": 10, "restriction": 0,
            "autoRemovalTiming": 0, "minTurns": 1, "maxTurns": 1, "removeAtBattleEnd": False,
            "traits": [{"code": 21, "dataId": 4, "value": 1.10}, {"code": 21, "dataId": 1, "value": 1.10}],
            "note": "<Passive State>\nPasif ketajaman pikiran: Meningkatkan Serangan Sihir (MAT) +10% dan Max MP +10% permanen."
        },
        62: {
            "name": "Pasif: Fleet Footed", "iconIndex": 82, "priority": 10, "restriction": 0,
            "autoRemovalTiming": 0, "minTurns": 1, "maxTurns": 1, "removeAtBattleEnd": False,
            "traits": [{"code": 21, "dataId": 6, "value": 1.15}, {"code": 22, "dataId": 1, "value": 0.05}],
            "note": "<Passive State>\nPasif langkah gesit: Meningkatkan Kecepatan (AGI) +15% dan Peluang Menghindar (EVA) +5% permanen."
        }
    }

    # Apply groups
    for group in [canonical, tactical, stat_stages, battle_modes, univ_passives]:
        for sid, data in group.items():
            st = new_states[sid]
            st.update(data)

    # 6. Preserved Race Passives (IDs 214-225)
    for sid in range(214, 226):
        if sid < len(existing_states) and existing_states[sid]:
            new_states[sid] = existing_states[sid]

    # 7. Preserved Class Passives (IDs 226-275)
    for sid in range(226, 276):
        if sid < len(existing_states) and existing_states[sid]:
            new_states[sid] = existing_states[sid]

    return new_states

def update_skills_database(skills):
    # Mapping table of buffs/stances to new state IDs
    skill_state_map = {
        # Class skills
        13: [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}], # Battle Cry -> ATK Up
        17: [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # War Howl -> ATK Up, DEF Up
        25: [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # King's Dominion -> ATK Up, DEF Up
        30: [{"code": 21, "dataId": 50, "value1": 1.0, "value2": 0}], # Berserker Frenzy -> Berserk Mode
        39: [{"code": 21, "dataId": 20, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # Knight's Challenge -> Taunt, DEF Up
        43: [{"code": 21, "dataId": 20, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # Divine Provocation -> Taunt, DEF Up
        53: [{"code": 21, "dataId": 20, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 31, "value1": 1.0, "value2": 0}], # Dread Provocation -> Taunt, ATK Down
        59: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 41, "value1": 1.0, "value2": 0}], # Dragon Scale Guard -> DEF Up, Barrier
        65: [{"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 39, "value1": 1.0, "value2": 0}], # Dragon King Awakening -> Speed Up, Crit Focus
        72: [{"code": 21, "dataId": 51, "value1": 1.0, "value2": 0}], # Dragon Stance -> Dragon Stance
        76: [{"code": 21, "dataId": 55, "value1": 1.0, "value2": 0}], # Chi Hyper-Burst -> Chi Hyper-Burst
        81: [{"code": 21, "dataId": 54, "value1": 1.0, "value2": 0}], # State of Nirvana -> State of Nirvana
        107: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 36, "value1": 1.0, "value2": 0}], # Granite Wall -> DEF Up, MDF Up
        111: [{"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 40, "value1": 1.0, "value2": 0}], # Tailwind Aura -> Speed Up, Evasion Up
        115: [{"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}], # Voltage Arc -> Speed Up
        118: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 36, "value1": 1.0, "value2": 0}], # Frost Armor -> DEF Up, MDF Up
        120: [{"code": 21, "dataId": 13, "value1": 1.0, "value2": 0}], # Glacial Cataclysm -> Freeze
        122: [{"code": 21, "dataId": 40, "value1": 1.0, "value2": 0}], # Magnetic Repulsion -> Evasion Up
        140: [{"code": 21, "dataId": 19, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}], # Grand Haste -> Haste, Speed Up
        144: [ # Purify Status -> Remove ailments
            {"code": 22, "dataId": 4, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 5, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 6, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 7, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 8, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 9, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 10, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 11, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 12, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 14, "value1": 1.0, "value2": 0},
            {"code": 22, "dataId": 16, "value1": 1.0, "value2": 0}
        ],
        146: [{"code": 21, "dataId": 36, "value1": 1.0, "value2": 0}], # Sacred Ward -> MDF Up
        163: [{"code": 21, "dataId": 56, "value1": 1.0, "value2": 0}], # Ancestral Spirit Ward -> Ancestral Protection
        194: [{"code": 21, "dataId": 39, "value1": 1.0, "value2": 0}], # Eagle Eye -> Crit Focus
        196: [{"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 39, "value1": 1.0, "value2": 0}], # Hawkeye Precision -> Speed Up, Crit Focus
        200: [{"code": 21, "dataId": 39, "value1": 1.0, "value2": 0}], # Focus Energy -> Crit Focus
        201: [{"code": 21, "dataId": 39, "value1": 1.0, "value2": 0}], # Dead Eye Shot -> Crit Focus
        207: [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}], # Wild Stride Aura -> ATK Up, Speed Up
        212: [{"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 40, "value1": 1.0, "value2": 0}], # Gale Step -> Speed Up, Evasion Up
        221: [{"code": 21, "dataId": 52, "value1": 1.0, "value2": 0}], # Shadow Meld -> Shadow Mode
        224: [{"code": 21, "dataId": 40, "value1": 1.0, "value2": 0}], # Shadow Clone Trick -> Evasion Up
        230: [{"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}, {"code": 21, "dataId": 39, "value1": 1.0, "value2": 0}], # Phantom Step -> Speed Up, Crit Focus

        # Legacy / Monster skills redirection
        263: [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}], # Battle Cry -> ATK Up
        267: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # Solid Stance -> DEF Up
        271: [{"code": 21, "dataId": 41, "value1": 1.0, "value2": 0}], # Intercept -> Barrier
        272: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # Shield Wall -> DEF Up
        274: [{"code": 21, "dataId": 31, "value1": 1.0, "value2": 0}], # Suppressing Strike -> ATK Down
        276: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # Fortified Line -> DEF Up
        279: [{"code": 21, "dataId": 34, "value1": 1.0, "value2": 0}], # Inner Focus -> MAT Up
        280: [{"code": 21, "dataId": 12, "value1": 1.0, "value2": 0}], # Low Sweep -> Slow
        282: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # Counter Stance -> DEF Up
        291: [{"code": 21, "dataId": 50, "value1": 1.0, "value2": 0}], # Frenzy -> Berserk Mode
        297: [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}], # War Cry -> ATK Up
        298: [{"code": 21, "dataId": 41, "value1": 1.0, "value2": 0}], # Knight's Aegis -> Barrier
        301: [{"code": 21, "dataId": 41, "value1": 1.0, "value2": 0}], # Vanguard Intercept -> Barrier
        310: [{"code": 21, "dataId": 51, "value1": 1.0, "value2": 0}], # Dragon Stance -> Dragon Stance
        319: [{"code": 21, "dataId": 51, "value1": 1.0, "value2": 0}], # Draconic Pact -> Dragon Stance
        321: [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}], # Wyvern Summon -> ATK Up
        327: [{"code": 21, "dataId": 30, "value1": 1.0, "value2": 0}], # King's Command -> ATK Up
        332: [{"code": 21, "dataId": 38, "value1": 1.0, "value2": 0}], # Vanguard Charge -> Speed Up
        335: [{"code": 21, "dataId": 50, "value1": 1.0, "value2": 0}], # Final Ignition -> Berserk Mode
        339: [{"code": 21, "dataId": 41, "value1": 1.0, "value2": 0}], # Bulwark of Light -> Barrier
        341: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # Bulwark Stance -> DEF Up
        343: [{"code": 21, "dataId": 41, "value1": 1.0, "value2": 0}], # Sanctuary of Light -> Barrier
        346: [{"code": 21, "dataId": 41, "value1": 1.0, "value2": 0}], # Divine Citadel -> Barrier
        347: [{"code": 21, "dataId": 53, "value1": 1.0, "value2": 0}], # Avatar of Guardian -> Avatar of Guardian
        355: [{"code": 21, "dataId": 55, "value1": 1.0, "value2": 0}], # Chi Hyper-Burst -> Chi Hyper-Burst
        357: [{"code": 21, "dataId": 32, "value1": 1.0, "value2": 0}], # Iron Body -> DEF Up
        361: [{"code": 21, "dataId": 55, "value1": 1.0, "value2": 0}], # Chi Life Transmutation -> Chi Hyper-Burst
        462: [{"code": 21, "dataId": 23, "value1": 0.35, "value2": 0}], # Petrifying Gaze -> Petrify (ID 23)
        554: [{"code": 21, "dataId": 41, "value1": 1.0, "value2": 0}], # Aether Barrier -> Barrier (ID 41)
        559: [{"code": 21, "dataId": 52, "value1": 1.0, "value2": 0}]  # Shadow Dash -> Shadow Mode (ID 52)
    }

    for s in skills:
        if not s: continue
        sid = s["id"]
        if sid in skill_state_map:
            # Replace or set effects
            s["effects"] = skill_state_map[sid]

    return skills

def main():
    for p in PATHS:
        if not os.path.exists(p):
            print(f"Skipping non-existent path: {p}")
            continue

        states_file = os.path.join(p, "States.json")
        skills_file = os.path.join(p, "Skills.json")

        print(f"Processing {p}...")
        with open(states_file, "r", encoding="utf-8") as f:
            existing_states = json.load(f)

        new_states = build_streamlined_states(existing_states)

        with open(states_file, "w", encoding="utf-8") as f:
            json.dump(new_states, f, indent=2, ensure_ascii=False)
        print(f"  -> Successfully updated {states_file} ({len(new_states)} entries)")

        with open(skills_file, "r", encoding="utf-8") as f:
            skills = json.load(f)

        updated_skills = update_skills_database(skills)

        with open(skills_file, "w", encoding="utf-8") as f:
            json.dump(updated_skills, f, indent=2, ensure_ascii=False)
        print(f"  -> Successfully updated {skills_file} ({len(updated_skills)} entries)")

if __name__ == "__main__":
    main()
