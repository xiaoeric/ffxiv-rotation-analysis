from enum import Enum

actions = {
    "dnc": {
        "std_stp": "Standard Step",
        "tch_stp": "Technical Step",
        "stp": "Step",
        "dev": "Devilment",
        "til": "Tillana",
        "flo": "Flourish",
        "dwn": "Dance of the Dawn",
        "fd4": "Fan Dance IV",
        "ldn": "Last Dance",
        "fd3": "Fan Dance III",
        "fin": "Finishing Move",
        "sab": "Saber Dance",
        "gcd": "Priority GCD",
        "cas": "Cascade",
        "fou": "Fountain",
        "rev": "Reverse Cascade",
        "fal": "Fountainfall",
        "fd1": "Fan Dance I",
        "fd2": "Fan Dance II",
    },
    "whm": {
        "gl3": "Glare III",
        "dia": "Dia",
        "pom": "Presence of Mind",
        "ass": "Assize",
        "gl4": "Glare IV",
        "dbn": "Divine Benison",
        "rap": "Afflatus Rapture",
        "ple": "Plenary Indulgence",
        "mis": "Afflatus Misery",
        "aqv": "Aquaveil",
        "rgn": "Regen",
        "asy": "Asylum",
        "tmp": "Temperance",
        "dcr": "Divine Caress",
        "trg": "Tetragrammaton",
    },
    "ast": {
        "str": "Earthly Star",
        "mal": "Fall Malefic",
        "com": "Combust III",
        "spd": "Lightspeed",
        "div": "Divination",
        "pl1": "Play I",
        "min": "Minor Arcana",
        "drw": "Draw",
        "orc": "Oracle",
    }
}

rotations = {
    "dnc": {
        "opener_single_100": [
            "std_stp",
            "step",
            "step",
            "std_stp",
            "tch_stp",
            "step",
            "step",
            "step",
            "step",
            "tch_stp",
            "dev",
            "til",
            "flo",
            "dwn",
            "fd4",
            "ldn",
            "fd3",
            "fin",
            "sab",
            "gcd",
            "gcd",
            "gcd",
            "gcd",
        ],
        "combo_single": [
            "cas",
            "fou",
            "rev",
            "fal",
            "cas",
            "fou",
            "rev",
            "fal",
        ],
    },
    "whm": {
        "opener_single_100": [
            "gl3",
            "dia",
            "gl3",
            "gl3",
            "pom",
            "gl4",
            "ass",
            "gl4",
            "gl3",
            "gl3",
            "gl3",
            "gl3",
            "gl3",
            "gl3",
            "gl4",
            "dia",
        ],
        "rotation_single": [
            # start with blood lily and 1 lilies
            "rgn",  # -5.0s  # until 13.0s

            "gl3",  # -2.5s
              
            "dia",  # 0.00s


            "gl3",  # 2.50s
              "asy",         # recast 94.0s
            "gl3",  # 5.00s
              "pom",         # until 21.5s, recast 126.5s
            ### BURST WINDOW START ###
            "gl4",  # 7.50s
              "ass",         # recast 47.5s

            "gl4",  # 9.50s
            
            
            "mis",  # 11.5s
              "dbn",         # recast 41.5s
              "aqv",         # recast 73.0s
            "gl3",  # 13.5s
            
            "gl3",  # 15.5s
            
            "gl3",  # 17.5s
            
            "gl3",  # 19.5s # 20.0s: 2 lilies
              "trg",        # recast 81.0s
            "gl3",  # 21.5s
            
            "gl4",  # 24.0s
            
            
            "dia",  # 26.5s  # remain 3.50s, until 56.5s
            ### BURST WINDOW END ###


            "rap",  # 29.0s
            
            "gl3",  # 31.5s
            
            "gl3",  # 34.0s
            
            "gl3",  # 36.5s
            
            "gl3",  # 39.0s  # 40.0s: 2 lilies
            
            "gl3",  # 41.5s
              "dbn",         # recast 73.0s
            "gl3",  # 44.0s
            
            "gl3",  # 46.5s
              "ass",         # recast 87.5s
            "gl3",  # 49.0s
            
            "gl3",  # 51.5s
            
            "gl3",  # 54.0s
            
            "dia",  # 56.5s  # remain 0.00s, until 86.5s
            
            
            "gl3",  # 59.0s  # 60.0s: 3 lilies
              "ple",         # until 70.5s, recast 120.5s
            "rap",  # 61.5s
            
            "gl3",  # 64.0s
            
            "gl3",  # 66.5s
            
            "gl3",  # 69.0s
            
            "gl3",  # 71.5s
              "dbn",         # recast 103.0s
            "rap",  # 74.0s
              "aqv",         # recast 135.5s
            "gl3",  # 76.5s
            
            "gl3",  # 79.0s  # 80.0s: 2 lilies
            
            "gl3",  # 81.5s
              "trg",         # recast 143.0s
            "gl3",  # 84.0s
            
            "dia",  # 86.5s  # remain 0.00s, until 116.5s
              
              "ass",         # recast 127.5s
            "gl3",  # 89.0s
            
            "gl3",  # 91.5s
            
            "gl3",  # 94.0s
              "asy",         # recast 185.5s
            "mis",  # 96.5s
            
            "rap",  # 99.0s  # 100.0s: 2 lilies
            
            "gl3",  # 101.5s
              "dbn",         # recast: 133.0s
            "gl3",  # 104.0s
            
            "gl3",  # 106.5s

            "gl3",  # 109.0s
            
            "rap",  # 111.5s
            
            "gl3",  # 114.0s
            
            "dia",  # 116.5s # remain 0.00s, until 146.5s/26.5s
            
            
            "gl3",  # 119.0s # 120.0s: 2 lilies
              "ple",         # until 130.5s, recast 180.5s
            "gl3",  # 121.5s
            
            "rap",  # 124.0s
        #   "pom",           # until 141.5s, recast 246.5s
        ],
        # "combo_partymit": [
        #     "gl3",
        #     "tmp",
        #     "gl3",
        #     "dcr",
        #     "gl3"
        # ],
    },
    "ast": {
        "opener_single_100": [
            "str",
            "mal",
            "com",
            "spd",
            "mal",
            "mal",
            "div",
            "pl1",
            "mal",
            "min",
            "drw",
            "mal",
            "pl1",
            "orc",
            "mal",
            "mal",
            "mal",
            "mal",
            "mal",
            "com",
            "mal",
        ]
    }
}

action_change = {
    "whm": {
        "Presence of Mind": "Presence/Glare IV",
        "Glare IV": "Presence/Glare IV",
        "Temperance": "Temp/Div Car",
        "Divine Caress": "Temp/Div Car",
    },
    "dnc": {
        "Devilment": "Devil/Star Dance",
        "Starfall Dance": "Devil/Star Dance",
        "Emboite": "Cascade",
        "Entrechat": "Fountain",
        "Jete": "Reverse Cascade",
        "Pirouette": "Fountainfall",
        "Standard Finish": "Standard Step",
        "Single Standard Finish": "Standard Step",
        "Double Standard Finish": "Standard Step",
        "Technical Finish": "Technical Step",
        "Single Technical Finish": "Technical Step",
        "Double Technical Finish": "Technical Step",
        "Triple Technical Finish": "Technical Step",
        "Quadruple Technical Finish": "Technical Step",
        "Improvised Finish": "Improvisation",
        "Tillana": "Technical Step",
        "Finishing Move": "Standard Step",
        "Dance of the Dawn": "Saber Dance",
        "Ending": "Closed Position",
    },
    "ast": {
        "Macrocosmos": "M*crocosmos",
        "Microcosmos": "M*crocosmos",
        "Divination": "Div/Oracle",
        "Oracle": "Div/Oracle",
        "Neutral Sect": "Neutral/Sun",
        "Sun Sign": "Neutral/Sun",
        "Astral Draw": "Draw",
        "Umbral Draw": "Draw",
        "The Balance": "Play I",
        "The Arrow": "Play II",
        "The Spire": "Play III",
        "The Spear": "Play I",
        "The Bole": "Play II",
        "The Ewer": "Play III",
        "Lord of Crowns": "Minor Arcana",
        "Lady of Crowns": "Minor Arcana",
        "Stellar Detonation": "Earthly Star",
    },
    "smn": {
        "Searing Light": "Searing",
        "Searing Flash": "Searing",
        "Astral Impulse": "Ruin III",
        "Astral Flare": "Tri-Disaster",
        "Deathflare": "Astral Flow",
        "Ruby Rite": "Gemshine",
        "Topaz Rite": "Gemshine",
        "Emerald Rite": "Gemshine",
        "Summon Bahamut": "Summon",
        "Summon Phoenix": "Summon",
        "Fountain of Fire": "Ruin III",
        "Brand of Purgatory": "Tri-Disaster",
        "Rekindle": "Astral Flow",
        "Enkindle Bahamut": "Enkindle",
        "Enkindle Phoenix": "Enkindle",
        "Ruby Catastrophe": "Precious Brilliance",
        "Topaz Catastrophe": "Precious Brilliance",
        "Emerald Catastrophe": "Precious Brilliance",
        "Crimson Cyclone": "Astral Flow",
        "Crimson Strike": "Astral Flow",
        "Mountain Buster": "Astral Flow",
        "Slipstream": "Astral Flow",
        "Summon Solar Bahamut": "Summon",
        "Enkindle Solar Bahamut": "Enkindle",
        "Umbral Impulse": "Ruin III",
        "Umbral Flare": "Tri-Disaster",
        "Sunflare": "Astral Flow",
    },
    "sch": {
        "Chain Stratagem": "Chain/Baneful",
        "Baneful Impaction": "Chain/Baneful",
        "Summon Seraph": "Seraph/Consolation",
        "Consolation": "Seraph/Consolation",
        "Manifestation": "Adloquium",
        "Accession": "Concitation",
        "Dissolve Union": "Aetherpact",
    },
    "drk": {
        "Salted Earth": "Salted Earth/Dark",
        "Salt and Darkness": "Salted Earth/Dark",
        "Living Shadow": "Living/Disesteem",
        "Disesteem": "Living/Disesteem",
        "Scarlet Delirium": "Bloodspiller",
        "Comeuppance": "Bloodspiller",
        "Torcleaver": "Bloodspiller",
        "Impalement": "Quietus",
        "Release Grit": "Grit",
    },
    "war" : {
        "Release Defiance": "Defiance",
        "Inner Chaos": "Fell Cleave",
        "Chaotic Cyclone": "Decimate",
        "Primal Wrath": "Inner Release",
        "Primal Ruination": "Primal Rend",
    },
    "sge": {
        "Eukrasian Diagnosis": "Diagnosis",
        "Eukrasian Prognosis II": "Prognosis",
        "Eukrasian Dosis III": "Dosis III",
        "Eukrasian Dyskrasia": "Dyskrasia II",
    },
    "mch": {
        "Barrel Stabilizer": "Barrel/Field",
        "Full Metal Field": "Barrel/Field",
        "Detonator": "Wildfire",
        "Chain Saw": "Chain/Excavator",
        "Excavator": "Chain/Excavator"
    },
    "brd": {
        "Barrage": "Barrage/Resonant",
        "Resonant Arrow": "Barrage/Resonant",
        "The Wanderer's Minuet": "Wanderer's/Pitch",
        "Pitch Perfect": "Wanderer's/Pitch",
        "Radiant Finale": "Radiant",
        "Radiant Encore": "Radiant",
        "Apex Arrow": "Arrow",
        "Blast Arrow": "Arrow",
    },
    "blm": {
        "Retrace": "Ley Lines",
        "Blizzard": "Paradox",
        "Fire": "Paradox",
    },
    "rdm": {
        "Enchanted Riposte": "Riposte",
        "Enchanted Zwerchhau": "Zwerchhau",
        "Enchanted Redoublement": "Redoublement",
        "Enchanted Moulinet": "Moulinet",
        "Enchanted Moulinet Deux": "Moulinet",
        "Enchanted Moulinet Trois": "Moulinet",
        "Enchanted Reprise": "Reprise",
        "Embolden": "Embolden/Vice",
        "Vice of Thorns": "Embolden/Vice",
        "Verflare": "Verthunder III",
        "Verholy": "Veraero III",
        "Scorch": "Jolt III",
        "Resolution": "Jolt III",
        "Grand Impact": "Jolt III",
        "Prefulgence": "Manafication",
    },
    "pld": {
        "Release Iron Will": "Iron Will",
        "Fight or Flight": "Fight/Goring",
        "Goring Blade": "Fight/Goring",
        "Supplication": "Atonement",
        "Sepulchre": "Atonement",
        "Blade of Faith": "Confiteor",
        "Blade of Truth": "Confiteor",
        "Blade of Valor": "Confiteor",
        "Blade of Honor": "Imperator",
    },
    "drg": {
        "High Jump": "Jump/Mirage",
        "Mirage Dive": "Jump/Mirage",
        "Dragonfire Dive": "Dragonfire/Rise",
        "Rise of the Dragon": "Dragonfire/Rise",
        "Geirskogul": "Geir/Nastrond",
        "Nastrond": "Geir/Nastrond",
        "Stardiver": "Star",
        "Starcross": "Star",
        "Drakesbane": "Fang and Claw",
        "Raiden Thrust": "True Thrust",
        "Draconian Fury": "Doom Spike",
    },
    "sam": {
        "Higanbana": "Iaijutsu",
        "Tenka Goken": "Iaijutsu",
        "Midare Setsugekka": "Iaijutsu",
        "Tendo Goken": "Iaijutsu",
        "Tendo Setsugekka": "Iaijutsu",
        "Kaeshi: Goken": "Tsubame-gaeshi",
        "Kaeshi: Setsugekka": "Tsubame-gaeshi",
        "Tendo Kaeshi Goken": "Tsubame-gaeshi",
        "Tendo Kaeshi Setsugekka": "Tsubame-gaeshi",
        "Kaeshi: Namikiri": "Ogi Namikiri",
        "Ikishoten": "Ikishoten/Zanshin",
        "Zanshin": "Ikishoten/Zanshin",
    },
    "nin": {
        "Bunshin": "Bunshin/Phantom",
        "Phantom Kamaitachi": "Bunshin/Phantom",
        "Fuma Shuriken": "Ninjutsu",
        "Katon": "Ninjutsu",
        "Raiton": "Ninjutsu",
        "Hyoton": "Ninjutsu",
        "Huton": "Ninjutsu",
        "Doton": "Ninjutsu",
        "Suiton": "Ninjutsu",
        "Goka Mekkyaku": "Ninjutsu",
        "Hyosho Ranryu": "Ninjutsu",
        "Deathfrog Medium": "Hellfrog Medium",
        "Zesho Meppo": "Bhavacakra",
        "Tenri Jindo": "Ten Chi Jin",
    },
    "gnb": {
        "No Mercy": "Mercy/Break",
        "Sonic Break": "Mercy/Break",
        "Bloodfest": "Bloodfest/Reign",
        "Reign of Beasts": "Bloodfest/Reign",
        "Savage Claw": "Gnashing Fang",
        "Wicked Talon": "Gnashing Fang",
        "Jugular Rip": "Continuation",
        "Abdomen Tear": "Continuation",
        "Eye Gouge": "Continuation",
        "Hypervelocity": "Continuation",
        "Fated Brand": "Continuation",
        "Noble Blood": "Bloodfest/Reign",
        "Lion Heart": "Bloodfest/Reign",
    },
    "mnk": {
        "Enlightened Meditation": "Meditation/Enlight",
        "Enlightenment": "Meditation/Enlight",
        "Forbidden Meditation": "Forbidden",
        "The Forbidden Chakra": "Forbidden",
        "Riddle of Earth": "Earth",
        "Earth's Reply": "Earth",
        "Riddle of Fire": "Fire",
        "Fire's Reply": "Fire",
        "Riddle of Wind": "Wind",
        "Wind's Reply": "Wind",
        "Elixir Burst": "Masterful Blitz",
        "Rising Phoenix": "Masterful Blitz",
        "Phantom Rush": "Masterful Blitz",
        "Celestial Revolution": "Masterful Blitz",
    },
}

# initially a good idea, since few situations
# in which you need to weave between single target
# and aoe, so this could save a handful of accessible
# hotbar slots, but this is ultimately made more
# complicated  by level sync, and the fact that at
# some levels you don't have access to an action's
# aoe version or vice versa
aoe_to_single = {
    "smn": {
        "Tri-disaster": "Ruin III",
        "Precious Brilliance": "Gemshine",
        "Painflare": "Necrotize",
        "Energy Siphon": "Energy Drain",
    },
    "dnc": {
        "Windmill": "Cascade",
        "Bladeshower": "Fountain",
        "Rising Windmill": "Reverse Cascade",
        "Bloodshower": "Fountainfall",
        "Fan Dance II": "Fan Dance",
    }
}

limit_breaks = [
    # Tank
    "Shield Wall",
    "Stronghold",
    "Last Bastion",
    "Land Waker",
    "Dark Force",
    "Gunmetal Soul",
    # Phys Ranged
    "Big Shot",
    "Desperado",
    "Sagittarius Arrow",
    "Satellite Beam",
    "Crimson Lotus",
    # Mag Ranged
    "Skyshard",
    "Starstorm",
    "Meteor",
    "Teraflare",
    "Vermillion Scourge",
    "Chromatic Fantasy",
    # Melee
    "Braver",
    "Bladedance",
    "Final Heaven",
    "Dragonsong Dive",
    "Chimatsuri",
    "Doom of the Living",
    "The End",
    "World-swallower",
]

dashes = [
    "En Avant",  # DNC
    "Aetherial Shift",  # WHM
    "Shadowstride",  # DRK
    "Onslaught",  # WAR
    "Ruin II",  # SCH, technically not a dash but im mapping it to the dash button as a movement utility
    "Icarus",  # SGE
    "Repelling Shot"  # BRD
    "Aetherial Manipulation",  # BLM
    "Between the Lines",
    "Corps-a-Corps",  # RDM,
    "Displacement",
    "Reprise",
    "Peloton",  # ranged
    "Intervene",  # PLD
    "Hissatsu: Gyoten",  # SAM
    "Hissatsu: Yaten",
    "Trajectory",  # GNB
    "Thunderclap",  # MNK
]

toggles = [
    "Summon Eos",  # SCH
    "Summon Carbuncle",  # SMN
    "Closed Position",
    "Ending",  # DNC
    "Grit",
    "Release Grit",  # DRK
    "Defiance",
    "Release Defiance",  # WAR
    "Iron Will",
    "Release Iron Will",
    "Royal Guard",  # GNB
    "Release Royal Guard",
]

excluded_actions = ["Medicated", "Sprint"] + limit_breaks + dashes + toggles

job_code_to_slug = {
    "whm": "WhiteMage",
    "ast": "Astrologian",
    "dnc": "Dancer",
    "smn": "Summoner",
    "sch": "Scholar",
    "drk": "DarkKnight",
    "war": "Warrior",
    "sge": "Sage",
    "mch": "Machinist",
    "brd": "Bard",
    "blm": "BlackMage",
    "rdm": "RedMage",
    "pld": "Paladin",
    "drg": "Dragoon",
    "sam": "Samurai",
    "nin": "Ninja",
    "mnk": "Monk",
    "gnb": "Gunbreaker",
}

job_slug_to_code = {
    job_code_to_slug[code]: code for code in job_code_to_slug
}

keys = {
    "1": 0, 
    "2": 1, 
    "3": 2, 
    "4": 3, 
    "q": 4, 
    "e": 5, 
    "r": 6, 
    "f": 7, 
    "c": 8, 
    "v": 9, 
    "t": 10, 
    "g": 11
}

mods = {
    "": 0,
    "s": 1,
    "a": 2,
}

hotbar_keys = [m+k for k in keys for m in mods]
hotbar_idxr = {mk: i for i, mk in enumerate(hotbar_keys)}

keys_to_phys_coords = {
    "1": (0, 0),
    "2": (1, 0),
    "3": (2, 0),
    "4": (3, 0),
    "q": (0.5, 1),
    "e": (2.5, 1),
    "r": (3.5, 1),
    "f": (3.75, 2),
    "c": (3.25, 3),
    "v": (4.25, 3),
    "t": (4.5, 1),
    "g": (4.75, 2),
    "a": (0.75, 2),
    "d": (2.75, 2),
    "index": (2.5, 1.5),
    "ring": (0.5, 1.5),
}

a_side = ["q", "1", "2"]
d_side = ["e", "r", "f", "3", "4", "t", "g", "c", "v"]

key_difficulty = {
    "1": 1.5,
    "2": 1.5,
    "3": 1,
    "4": 1,
    "q": 0,
    "e": 0,
    "r": 0,
    "f": 0.5,
    "t": 1,
    "g": 1.5,
    "c": 2,
    "v": 2,
}

knock_immun_keybind = "sc"
second_wind_keybind = "av"
lucid_dreaming_keybind = "c"
swiftcast_keybind = "v"
rez_keybind = "av"
invuln_keybind = "av"

role_action_keybinds = {
    "tank": {
        "Rampart": "sv",
        "Low Blow": "a2",
        "Shirk": "s1",
        "Provoke": "1",
        "Interject": "a1",
        "Reprisal": "c",
        "Arm's Length": knock_immun_keybind,
    },
    "melee": {
        "Bloodbath": "v",
        "Leg Sweep": "ac",
        "Feint": "sv",
        "True North": "c",
        "Arm's Length": knock_immun_keybind,
        "Second Wind": second_wind_keybind,
    },
    "ranged": {
        "Leg Graze": "",
        "Foot Graze": "",
        # "Peloton": "s2",
        "Head Graze": "c",
        "Arm's Length": knock_immun_keybind,
        "Second Wind": second_wind_keybind,
    },
    "caster": {
        "Sleep": "ac",
        "Addle": "sv",
        "Lucid Dreaming": lucid_dreaming_keybind,
        "Swiftcast": swiftcast_keybind,
        "Surecast": knock_immun_keybind,
    },
    "healer": {
        "Repose": "a3",
        "Esuna": "sv",
        "Rescue": "ac",
        "Lucid Dreaming": lucid_dreaming_keybind,
        "Swiftcast": swiftcast_keybind,
        "Surecast": knock_immun_keybind,
    }
}

keybinds = {
    "whm": {
        "Glare III": "e",
        "Holy III": "q",
        "Dia": "r",
        "Afflatus Rapture": "f",
        "Presence/Glare IV": "se",
        "Assize": "sr",
        "Afflatus Misery": "sf",
        "Regen": "s4",
        "Tetragrammaton": "ae",
        "Divine Benison": "sq",
        "Asylum": "ar",
        "Afflatus Solace": "af",
        "Plenary Indulgence": "t",
        "Thin Air": "ag",
        "Aquaveil": "aq",
        "Temp/Div Car": "st",
        "Liturgy of the Bell": "2",
        "Medica III": "g",
        "Cure III": "sg",
        "Benediction": "1",
        "Cure II": "a1",
        "Raise": rez_keybind,
    } | role_action_keybinds["healer"],
    "ast": {
        "Fall Malefic": "e",
        "Gravity II": "q",
        "Combust III": "r",
        "Earthly Star": "se",
        "Draw": "4",
        "Play I": "2",
        "Div/Oracle": "1",
        "Celestial Intersection": "sq",
        "Lightspeed": "sr",
        "Minor Arcana": "3",
        "Play II": "s2",
        "Play III": "s3",
        "Helios Conjunction": "g",
        "Exaltation": "aq",
        "Essential Dignity": "ae",
        "Neutral/Sun": "st",
        "Aspected Benefic": "s4",
        "M*crocosmos": "a4",
        "Horoscope": "t",
        "Collective Unconscious": "sf",
        "Celestial Opposition": "f",
        "Benefic II": "a1",
        "Synastry": "a2",
        "Ascend": rez_keybind,
        "Helios": "sg",
    } | role_action_keybinds["healer"],
    "sch": {
        "Broil IV": "e",
        "Art of War II": "q",
        "Biolysis": "r",
        "Energy Drain": "se",
        # "Ruin II": "",
        "Aetherflow": "f",
        "Chain/Baneful": "ae",
        "Concitation": "s1",
        "Adloquium": "1",
        "Seraph/Consolation": "4",
        "Whispering Dawn": "s4",
        "Recitation": "a1",
        "Indomitability": "sf",
        "Protraction": "sq",
        "Fey Blessing": "s3",
        "Expedient": "t",
        "Dissipation": "g",
        "Sacred Soil": "sr",
        "Excogitation": "aq",
        "Fey Illumination": "a4",
        "Emergency Tactics": "s2",
        "Seraphism": "sg",
        "Lustrate": "af",
        "Deployment Tactics": "3",
        "Aetherpact": "2",
        "Resurrection": rez_keybind,
    } | role_action_keybinds["healer"],
    "smn": {
        "Ruin III": "q",
        "Gemshine": "e",
        "Astral Flow": "r",
        "Necrotize": "f",
        "Summon": "t",
        "Ruin IV": "aq",
        "Searing": "1",
        "Summon Titan II": "3",
        "Summon Garuda II": "4",
        "Enkindle": "sr",
        "Summon Ifrit II": "2",
        "Energy Drain": "g",
        "Radiant Aegis": "st",
        "Tri-Disaster": "sq",
        "Lux Solaris": "at",
        "Precious Brilliance": "se",
        "Painflare": "sf",
        "Energy Siphon": "sg",
        "Resurrection": rez_keybind,
    } | role_action_keybinds["caster"],
    "rdm": {
        "Jolt III": "e",
        "Verthunder III": "r",
        "Veraero III": "q",
        "Verfire": "ar",
        "Verstone": "aq",
        "Fleche": "3",
        "Contre Sixte": "1",
        "Engagement": "4",
        "Riposte": "f",
        "Manafication": "t",
        "Redoublement": "af",
        "Embolden/Vice": "g",
        "Zwerchhau": "sf",
        "Acceleration": "ae",
        "Impact": "se",
        "Moulinet": "2",
        "Verthunder II": "sr",
        "Veraero II": "sq",
        "Magick Barrier": "sv",
        "Vercure": "sg",
        "Verraise": rez_keybind,
    } | role_action_keybinds["caster"],
    "brd": {
        "Burst Shot": "q",
        "Heartbreak Shot": "f",
        "Refulgent Arrow": "e",
        "Empyreal Arrow": "r",
        "Wanderer's/Pitch": "4",
        "Arrow": "g",
        "Ladonsbite": "sq",
        "Radiant": "3",
        "Barrage/Resonant": "ae",
        "Sidewinder": "sr",
        "Iron Jaws": "t",
        "Rain of Death": "sf",
        "Shadowbite": "se",
        "Raging Strikes": "s3",
        "Battle Voice": "s4",
        "Troubadour": "sv",
        "Army's Paeon": "a2",
        "Caustic Bite": "s1",
        "Mage's Ballad": "s2",
        "Nature's Minne": "v",
        "The Warden's Paean": "c",
    } | role_action_keybinds["ranged"],
    "mch": {
        "Checkmate": "f",
        "Double Check": "e",
        "Blazing Shot": "r",
        "Drill": "t",
        "Heated Split Shot": "q",
        "Heated Clean Shot": "aq",
        "Heated Slug Shot": "sq",
        "Chain/Excavator": "3",
        "Air Anchor": "g",
        "Hypercharge": "se",
        "Automaton Queen": "s3",
        "Barrel/Field": "sf",
        "Reassemble": "4",
        "Scattergun": "1",
        "Auto Crossbow": "sr",
        "Wildfire": "ar",
        "Tactician": "sv",
        "Dismantle": "v",
        "Bioblaster": "a1",
        "Queen Overdrive": "a3",
    } | role_action_keybinds["ranged"],
    "dnc": {
        "Saber Dance": "aq",
        "Cascade": "q",
        "Reverse Cascade": "r",
        "Fountainfall": "f",
        "Standard Step": "4",
        "Fountain": "e",
        "Fan Dance III": "g",
        "Technical Step": "1",
        "Last Dance": "s4",
        "Fan Dance": "t",
        "Flourish": "3",
        "Fan Dance IV": "a3",
        "Devil/Star Dance": "a1",
        "Shield Samba": "sv",
        "Bloodshower": "sf",
        "Fan Dance II": "st",
        "Curing Waltz": "v",
        "Windmill": "sq",
        "Bladeshower": "se",
        "Rising Windmill": "sr",
        "Improvisation": "2",
    } | role_action_keybinds["ranged"],
    "drk": {
        "Bloodspiller": "r",
        "Hard Slash": "q",
        "Souleater": "ae",
        "Syphon Strike": "e",
        "Edge of Shadow": "f",
        "Salted Earth/Dark": "2",
        "Living/Disesteem": "3",
        "Shadowbringer": "af",
        "Delirium": "ar",
        "Carve and Spit": "4",
        "The Blackest Night": "t",
        "Unleash": "sq",
        "Unmend": "aq",
        "Stalwart Soul": "se",
        "Oblation": "g",
        "Quietus": "sr",
        "Dark Missionary": "st",
        "Flood of Shadow": "sf",
        "Shadowed Vigil": "sg",
        "Dark Mind": "v",
        "Living Dead": invuln_keybind,
        "Abyssal Drain": "s4",
    },
    "war": {
        "Fell Cleave": "f",
        "Heavy Swing": "q",
        "Maim": "e",
        "Primal Rend": "af",
        "Storm's Path": "r",
        "Inner Release": "3",
        "Infuriate": "s3",
        "Upheaval": "4",
        "Storm's Eye": "ae",
        "Bloodwhetting": "t",
        "Decimate": "sf",
        "Mythril Tempest": "se",
        "Overpower": "sq",
        "Shake It Off": "st",
        "Damnation": "sg",
        "Tomahawk": "aq",
        "Thrill of Battle": "v",
        "Equilibrium": "c",
        "Orogeny": "s4",
        "Nascent Flash": "g",
        "Holmgang": invuln_keybind,
    },
    "blm": {
        "Fire IV": "e",
        "Paradox": "3",
        "Xenoglossy": "f",
        "Flare Star": "ar",
        "Transpose": "g",
        "High Thunder": "t",
        "Fire III": "ae",
        "Despair": "r",
        "Blizzard IV": "q",
        "Blizzard III": "aq",
        "Triplecast": "4",
        "Flare": "sr",
        "Ley Lines": "2",
        "Umbral Soul": "sg",
        "Amplifier": "af",
        "Manafont": "s4",
        "High Thunder II": "st",
        "High Fire II": "se",
        "Foul": "sf",
        "Manaward": "sv",
        "Freeze": "s1",
        "High Blizzard II": "sq",
    } | role_action_keybinds["caster"],
}

calcd_keybinds = {
"Glare III": "r",
"Cure": "1",
"Dia": "4",
"Medica": "s1",
"Raise": "ag",
"Cure II": "a1",
"Presence/Glare IV": "ae",
"Regen": "sf",
"Cure III": "sg",
"Holy III": "at",
"Medica III": "v",
"Benediction": "c",
"Afflatus Solace": "g",
"Asylum": "s4",
"Assize": "ar",
"Thin Air": "f",
"Tetragrammaton": "t",
"Divine Benison": "se",
"Plenary Indulgence": "a3",
"Afflatus Misery": "a4",
"Afflatus Rapture": "e",
"Temp/Div Car": "3",
"Aquaveil": "s3",
"Liturgy of the Bell": "st",
"Repose": "a2",
"Esuna": "q",
"Lucid Dreaming": "sr",
"Swiftcast": "af",
"Surecast": "2",
"Rescue": "s2",
}

# in order
role_actions = {
    "ranged": [
        "Leg Graze",
        "Second Wind",
        "Foot Graze",
        "Peloton",
        "Head Graze",
        "Arm's Length",
    ],
    "healer": [
        "Repose",
        "Esuna",
        "Lucid Dreaming",
        "Swiftcast",
        "Surecast",
        "Rescue",
    ],
}

job_actions = {
    "whm": [
        "Glare III",
        "Cure",
        "Dia",
        "Medica",
        "Raise",
        "Cure II",
        "Presence/Glare IV",
        "Regen",
        "Cure III",
        "Holy III",
        "Medica III",
        "Benediction",
        "Afflatus Solace",
        "Asylum",
        "Assize",
        "Thin Air",
        "Tetragrammaton",
        "Divine Benison",
        "Plenary Indulgence",
        "Afflatus Misery",
        "Afflatus Rapture",
        "Temp/Div Car",
        "Aquaveil",
        "Liturgy of the Bell",
    ] + role_actions["healer"],
    "ast": [
        "Fall Malefic",
        "Benefic",
        "Combust III",
        "Lightspeed",
        "Helios",
        "Ascend",
        "Essential Dignity",
        "Benefic II",
        "Draw",
        "Play I",
        "Play II",
        "Play III",
        "Aspected Benefic",
        "Helios Conjunction",
        "Gravity II",
        "Synastry",
        "Div/Oracle",
        "Collective Unconscious",
        "Celestial Opposition",
        "Earthly Star",
        "Minor Arcana",
        "Celestial Intersection",
        "Horoscope",
        "Neutral/Sun",
        "Exaltation",
        "M*crocosmos",
    ] + role_actions["healer"],
    "sch": [
        "Broil IV",
        "Biolysis",
        "Physick",
        "Resurrection",
        "Whispering Dawn",
        "Adloquium",
        "Concitation",
        "Fey Illumination",
        "Aetherflow",
        "Energy Drain",
        "Lustrate",
        "Art of War II",
        "Sacred Soil",
        "Indomitability",
        "Deployment Tactics",
        "Emergency Tactics",
        "Dissipation",
        "Excogitation",
        "Chain/Baneful",
        "Aetherpact",
        "Recitation",
        "Fey Blessing",
        "Seraph/Consolation",
        "Protraction",
        "Expedient",
        "Seraphism",
    ] + role_actions["healer"],
    "sge": [
        "Dosis III",
        "Diagnosis",
        "Kardia",
        "Prognosis",
        "Egeiro",
        "Physis II",
        "Phlegma III",
        "Eukrasia",
        "Soteria",
        "Druochole",
        "Dyskrasia II",
        "Kerachole",
        "Ixochole",
        "Zoe",
        "Pepsis",
        "Taurochole",
        "Toxikon II",
        "Haima",
        "Rhizomata",
        "Holos",
        "Panhaima",
        "Krasis",
        "Pneuma",
        "Psyche",
        "Philosophia",
    ] + role_actions["healer"],
    "dnc": [
        "Cascade",
        "Fountain",
        "Windmill",
        "Standard Step",
        "Reverse Cascade",
        "Bladeshower",
        "Fan Dance",
        "Rising Windmill",
        "Fountainfall",
        "Bloodshower",
        "Fan Dance II",
        "Curing Waltz",
        "Shield Samba",
        "Devil/Star Dance",
        "Fan Dance III",
        "Technical Step",
        "Flourish",
        "Saber Dance",
        "Improvisation",
        "Fan Dance IV",
        "Last Dance",
    ] + role_actions["ranged"],
}

action_idxr = {
    job: {
        a: i for i, a in enumerate(job_actions[job])
    } for job in job_actions
}

analogues = {
    "Druchole": "Lustrate",
    "Physis II": "Whispering Dawn",
    "Ixochole": "Indomitability",
    "Emergency Tactics": "Pepsis",
    "Taurochole": "Excogitation",
    "Ascend": "Resurrection",
    "Resurrection": "Raise",
    "Physick": "Diagnosis",
    "Kerachole": "Sacred Soil",
    "Divine Benison": "Celestial Intersection",
    "Verraise": "Resurrection",
    "Helios": "Medica",
    "Egeiro": "Resurrection",
    "Regen": "Aspected Benefic",
    "Benefic": "Cure",
    "Eukrasian Prognosis": "Succor",
    "Eukrasian Diagnosis": "Adloquium",
    "Medica III": "Helios Conjunction",
}

class BuffType(Enum):
    WINDOW = 1
    NEXT = 2

# seems like a great idea but would just be way too much work to model
# the specifics of game mechanics
durations = {
    "whm": {
        # spells, not abilities
        "Presence of Mind": (15, BuffType.WINDOW),
        # healing
        "Asylum": (24, BuffType.WINDOW),
        # mp consuming actions
        "Thin Air": (12, BuffType.NEXT),
        # aoe gcd healing
        "Plenary Indulgence": (10, BuffType.WINDOW),
        # healing
        "Temperance": (20, BuffType.WINDOW),
    },
    "ast": {
        # actions with cast times
        "Lightspeed": (15, BuffType.WINDOW),

    },
}



groups = {
    "whm": {
        "class": {
            "Glare III": "dps",
            "Holy III": "dps",
            "Dia": "dps",
            "Afflatus Rapture": "heal",
            "Presence/Glare IV": "dps",
            "Assize": "heal",
            "Afflatus Misery": "dps",
            "Lucid Dreaming": "buff",
            "Swiftcast": "buff",
            "Aetherial Shift": "move",
            "Sprint": "move",
            "Regen": "heal",
            "Tetragrammaton": "heal",
            "Divine Benison": "mit",
            "Asylum": "heal",
            "Afflatus Solace": "heal",
            "Plenary Indulgence": "buff",
            "Thin Air": "buff",
            "Aquaveil": "mit",
            "Temp/Div Car": "mit",
            "Rescue": "role",
            "Liturgy of the Bell": "heal",
            "Medica III": "heal",
            "Surecast": "role",
            "Benediction": "heal"
        }
    },
    "ast": {
        "class": {
            "Fall Malefic": "dps",
            "Gravity II": "dps",
            "Combust III": "dps",
            "Earthly Star": "heal",
            "Draw": "cards",
            "Play I": "cards",
            "Div/Oracle": "dps",
            "Celestial Intersection": "mit",
            "Lightspeed": "buff",
            "Minor Arcana": "cards",
            "Play II": "cards",
            "Play III": "cards",
            "Lucid Dreaming": "buff",
            "Sprint": "buff",
            "Helios Conjunction": "heal",
            "Exaltation": "mit",
            "Essential Dignity": "heal",
            "Neutral/Sun": "mit",
            "Aspected Benefic": "heal",
            "M*crocosmos": "heal",
            "Horoscope": "heal",
            "Swiftcast": "buff",
            "Collective Unconscious": "mit",
            "Celestial Opposition": "heal",
            "Rescue": "role",
            "Surecast": "role",
        }
    }
}

zones = {
    57: "Dungeons (Endgame)",
    66: "Alliance Raids (Chaotic)",
    63: "Jeuno: The First Walk",
    58: "Trials I (Extreme)",
    64: "Trials (Unreal)",
    65: "Futures Rewritten",
    62: "AAC Light-Heavyweight"
}