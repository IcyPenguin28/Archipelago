from __future__ import annotations

from typing import TYPE_CHECKING, NamedTuple
from enum import Enum
from BaseClasses import ItemClassification, Location

from . import items
from .items import DotDItem
from .regions import CATACOMBS_SUBREGION_LOCATIONS, TWILIGHT_FALLS_SUBREGION_LOCATIONS, \
    VALLEY_OF_AVALAR_SUBREGION_LOCATIONS, DRAGON_CITY_SUBREGION_LOCATIONS, \
    RUINS_OF_WARFANG_SUBREGION_LOCATIONS, THE_DAM_SUBREGION_LOCATIONS, \
    THE_DESTROYER_SUBREGION_LOCATIONS, BURNED_LANDS_SUBREGION_LOCATIONS, \
    FLOATING_ISLANDS_SUBREGION_LOCATIONS

if TYPE_CHECKING:
    from .world import DotDWorld

class DotDLocationType(Enum):
    BLUE_GEM = 0        #CF = Collected
    HEALTH_GEM = 1      #CF = Collected
    MANA_GEM = 2        #CF = Collected
    ELITE = 3           #CF = Collected
    ARMOR_CHEST = 4     #CF = Collected
    LEVEL_CLEAR = 5     #01 = Collected
    GALLERY = 6         #01 = Collected
    OBJECTIVE = 7       #02 = Collected

class DotDLocationData(NamedTuple):
    type: DotDLocationType
    level_id: int
    sector: int
    address: int
    id: int

# Every location must have a unique integer ID associated with it.
# We will have a lookup from location name to ID here that, in world.py, we will import and bind to the world class.
# Even if a location doesn't exist on specific options, it must be present in this lookup.

# NOTE Future Dragonsoul here, I changed the lookup so that we can have access to all the location
# data in one place, like some other APWorlds do. I didn't want to have to make yet another lookup
# for sector data to use for the gem coloring thing.

# Lookup reference: 1-99: Blue Gem Clusters
#                   101-120: Health Gems
#                   201-220: Mana Gems
#                   301-308: Elite Enemies
#                   401-418: Armor Chests
#                   501-510: Level Clears
#                   601-604: Gallery Unlocks
#                   701-722: Objectives Complete
LOCATION_TABLE = {
    "Catacombs Blue Gem - Weight Room": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 0, 0x00A2F318, 1
    ),
    "Catacombs Blue Gem - Waterfall Room Under Right Breakable Stone": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 3, 0x00A2F380, 2
    ),
    "Catacombs Blue Gem - Waterfall Room Under Left Breakable Stone": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 3, 0x00A2F41C, 3
    ),
    "Catacombs Blue Gem - Waterfall Room Pillars 2": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 3, 0x00A30428, 4
    ),
    "Catacombs Blue Gem - Waterfall Room Top Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 3, 0x00A2F34C, 5
    ),
    "Catacombs Blue Gem - Waterfall Room Pillars 1": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 3, 0x00A304F8, 6
    ),
    "Catacombs Blue Gem - Waterfall Room Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 3, 0x00A2EB60, 7
    ),
    "Catacombs Blue Gem - Waterfall Room Near Breakable Stones": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 3, 0x00A2F110, 8
    ),
    "Catacombs Blue Gem - Waterfall Room Save Point": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 3, 0x00A2E958, 9
    ),
    "Catacombs Blue Gem - Before Wind Horn": DotDLocationData(
        DotDLocationType.BLUE_GEM, 10, 0, 0x00A304C4, 10
    ),
    "TF Blue Gem - Hero Grublin": DotDLocationData(
        DotDLocationType.BLUE_GEM, 20, 1, 0x00A2EFD8, 11
    ),
    "TF Blue Gem - Behind Vines": DotDLocationData(
        DotDLocationType.BLUE_GEM, 20, 1, 0x00A2EFA4, 12
    ),
    "TF Blue Gem - Bottom of Waterfall": DotDLocationData(
        DotDLocationType.BLUE_GEM, 20, 1, 0x00A2F3E8, 13
    ),
    "TF Blue Gem - Near Save Point": DotDLocationData(
        DotDLocationType.BLUE_GEM, 20, 1, 0x00A2F3B4, 14
    ),
    "TF Blue Gem - Before Wind Tunnel": DotDLocationData(
        DotDLocationType.BLUE_GEM, 20, 1, 0x00A2EF70, 15
    ),
    "TF Blue Gem - In Waterfall": DotDLocationData(
        DotDLocationType.BLUE_GEM, 20, 1, 0x00A2ED9C, 16
    ),
    "TF Blue Gem - End of Level": DotDLocationData(
        DotDLocationType.BLUE_GEM, 20, 1, 0x00A2ED68, 17
    ),
    "VoA Blue Gem - Near Passageway Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A32CFC, 18
    ),
    "VoA Blue Gem - Near Elite": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A32168, 19
    ),
    "VoA Blue Gem - Island": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A31B50, 20
    ),
    "VoA Blue Gem - Hidden Area": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A32134, 21
    ),
    "VoA Blue Gem - Above Passageway": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A31B84, 22
    ),
    "VoA Blue Gem - Near Hermit": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 2, 0x00A30B44, 23
    ),
    "VoA Blue Gem - Hermit Area Tunnels": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 2, 0x00A30B10, 24
    ),
    "VoA Blue Gem - Near Meadow Cave": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A30ADC, 25
    ),
    "VoA Blue Gem - Above Meadow Cave": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A30AA8, 26
    ),
    "VoA Blue Gem - Cheetah Village": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A30A74, 27
    ),
    "VoA Blue Gem - Between Passageway and Hidden Area": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A3219C, 28
    ),
    "VoA Blue Gem - On Top of Platform Near Island": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A309D8, 29
    ),
    "VoA Blue Gem - Right of Big Waterfall": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A309A4, 30
    ),
    "VoA Blue Gem - Near Raft": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A30970, 31
    ),
    "VoA Blue Gem - Behind Supply Cave": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A308D4, 32
    ),
    "VoA Blue Gem - Near Cheetah Village": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A30A40, 33
    ),
    "VoA Blue Gem - Under Platform Near Island": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A30A0C, 34
    ),
    "VoA Blue Gem - Left of Big Waterfall": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A3093C, 35
    ),
    "VoA Blue Gem - Near Supply Cave": DotDLocationData(
        DotDLocationType.BLUE_GEM, 30, 1, 0x00A30908, 36
    ),
    "DC Blue Gem - First Save Point": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 1, 0x00A310F4, 37
    ),
    "DC Blue Gem - Behind Catapult": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 2, 0x00A31058, 38
    ),
    # This one is weird; despite being in Sector 0, the script that gives the flags is in Sector 2
    # In vanilla, you can get infinite XP if you: load Sector 3 -> destroy the gem -> save -> reload -> repeat
    "DC Blue Gem - Near Armor Chest": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 0, 0x00A31024, 39
    ),
    "DC Blue Gem - Behind Shadow Gate Near Doors": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 3, 0x00A30F54, 40
    ),
    "DC Blue Gem - Above Fire": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 1, 0x00A30E1C, 41
    ),
    "DC Blue Gem - Near Torches Gate": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 1, 0x00A30DE8, 42
    ),
    "DC Blue Gem - Beginning of Ramparts": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 0, 0x00A30DB4, 43
    ),
    "DC Blue Gem - Broken Stairs Top": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 0, 0x00A30D80, 44
    ),
    "DC Blue Gem - Broken Stairs Bottom": DotDLocationData(
        DotDLocationType.BLUE_GEM, 40, 0, 0x00A30D4C, 45
    ),
    "RoW Blue Gem - Left Path Platform Under Trap": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 2, 0x00A2FA34, 46
    ),
    "RoW Blue Gem - Right Path Between Malefor Mural and Lever": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 1, 0x00A2FC3C, 47
    ),
    "RoW Blue Gem - Bridge Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 0, 0x00A2F894, 48
    ),
    "RoW Blue Gem - Bridge Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 0, 0x00A2F8C8, 49
    ),
    "RoW Blue Gem - Up Right Path Near Key": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 1, 0x00A2F860, 50
    ),
    "RoW Blue Gem - Left Path Long Platform": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 2, 0x00A2F82C, 51
    ),
    "RoW Blue Gem - Left Path Round Platform": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 2, 0x00A2F7F8, 52
    ),
    "RoW Blue Gem - Left Path Near Wallrun": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 2, 0x00A2F7C4, 53
    ),
    "RoW Blue Gem - Left Path Near Trap": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 2, 0x00A2F790, 54
    ),
    "RoW Blue Gem - Right Path Near Malefor Mural": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 1, 0x00A2F75C, 55
    ),
    "RoW Blue Gem - Right Path Near Tuning Forks": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 1, 0x00A2F728, 56
    ),
    "RoW Blue Gem - Right Path Near Lever": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 1, 0x00A2F6F4, 57
    ),
    "RoW Blue Gem - Left Path Small Pillar": DotDLocationData(
        DotDLocationType.BLUE_GEM, 60, 2, 0x00A2F4B8, 58
    ),
    "Dam Blue Gem - Near Save Point Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 80, 0, 0x00A32A58, 59
    ),
    "Dam Blue Gem - Near Save Point Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 80, 0, 0x00A327E8, 60
    ),
    "Dam Blue Gem - Middle": DotDLocationData(
        DotDLocationType.BLUE_GEM, 80, 1, 0x00A3240C, 61
    ),
    "Dam Blue Gem - Near Earth Wall": DotDLocationData(
        DotDLocationType.BLUE_GEM, 80, 2, 0x00A323D8, 62
    ),
    "Dam Blue Gem - Top": DotDLocationData(
        DotDLocationType.BLUE_GEM, 80, 2, 0x00A323A4, 63
    ),
    "Destroyer Blue Gem - Right Wrist Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 90, 1, 0x00A332AC, 64
    ),
    "Destroyer Blue Gem - Right Wrist Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 90, 1, 0x00A334B4, 65
    ),
    "Destroyer Blue Gem - Right Shoulder Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 90, 2, 0x00A33418, 66
    ),
    "Destroyer Blue Gem - Right Shoulder Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 90, 2, 0x00A33278, 67
    ),
    "Destroyer Blue Gem - Left Arm": DotDLocationData(
        DotDLocationType.BLUE_GEM, 90, 1, 0x00A31D58, 68
    ),
    "Destroyer Blue Gem - Hip Near Enemies": DotDLocationData(
        DotDLocationType.BLUE_GEM, 90, 1, 0x00A331A8, 69
    ),
    "Destroyer Blue Gem - Hip Near Dark Crystal": DotDLocationData(
        DotDLocationType.BLUE_GEM, 90, 1, 0x00A33174, 70
    ),
    "Destroyer Blue Gem - Under Right Armpit": DotDLocationData(
        DotDLocationType.BLUE_GEM, 90, 2, 0x00A33140, 71
    ),
    "BL Blue Gem - Bridge Before Last Ring Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 2, 0x00A33DD8, 72
    ),
    "BL Blue Gem - Last Ring Area Far Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 2, 0x00A338F8, 73
    ),
    "BL Blue Gem - Last Ring Area Far Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 2, 0x00A338C4, 74
    ),
    "BL Blue Gem - After Last Ring Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 2, 0x00A34014, 75
    ),
    "BL Blue Gem - Bridge Before Last Ring Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 2, 0x00A336BC, 76
    ),
    "BL Blue Gem - After Last Ring Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 2, 0x00A33CA0, 77
    ),
    "BL Blue Gem - Before Third Ring Middle": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 1, 0x00A32CC8, 78
    ),
    "BL Blue Gem - After Third Ring": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 1, 0x00A33A30, 79
    ),
    "BL Blue Gem - Before Third Ring Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 1, 0x00A33994, 80
    ),
    "BL Blue Gem - Before Third Ring Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 100, 1, 0x00A32C94, 81
    ),
    "FI Blue Gem - Big Bonus Island Ground": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A3233C, 82
    ),
    "FI Blue Gem - Lower Save Point Island Near Torch": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A32AC0, 83
    ),
    "FI Blue Gem - Big Bonus Island Middle": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A33758, 84
    ),
    "FI Blue Gem - Big Bonus Island Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A32370, 85
    ),
    "FI Blue Gem - Big Bonus Island Top": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A33654, 86
    ),
    "FI Blue Gem - Big Bonus Island Right": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A32100, 87
    ),
    "FI Blue Gem - Small Island Behind Wyvern Elite": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A307D0, 88
    ),
    "FI Blue Gem - Troll Island Top": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 2, 0x00A318E0, 89
    ),
    "FI Blue Gem - Above Doors": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A30768, 90
    ),
    "FI Blue Gem - Wyvern Elite Island": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A30804, 91
    ),
    "FI Blue Gem - Lower Save Point Island": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A31810, 92
    ),
    "FI Blue Gem - Torch Island Near Mana Gem": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A31844, 93
    ),
    "FI Blue Gem - Small Island Near Torch": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A31878, 94
    ),
    "FI Blue Gem - Big Island Near Doors": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A318AC, 95
    ),
    "FI Blue Gem - Hero Grublin Elite Island Middle": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 2, 0x00A31FFC, 96
    ),
    "FI Blue Gem - Hero Grublins": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 1, 0x00A33550, 97
    ),
    "FI Blue Gem - Hero Grublin Elite Island Top": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 2, 0x00A3079C, 98
    ),
    "FI Blue Gem - Troll Island Left": DotDLocationData(
        DotDLocationType.BLUE_GEM, 110, 2, 0x00A32030, 99
    ),
    "Catacombs Health Gem": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 10, 0, 0x00A2F2B0, 101
    ),
    "TF Health Gem": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 20, 1, 0x00A2EF08, 102
    ),
    "VoA Health Gem - Big Oak": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 30, 1, 0x00A31D24, 103
    ),
    "VoA Health Gem - Near Elite": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 30, 1, 0x00A31CF0, 104
    ),
    "VoA Health Gem - Hermit Area Tunnels": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 30, 2, 0x00A32D64, 105
    ),
    "DC Health Gem - Behind Bottom Shadow Gate Near Fire": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 40, 1, 0x00A31190, 106
    ),
    "DC Health Gem - Torches": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 40, 1, 0x00A3115C, 107
    ),
    "DC Health Gem - Ramparts Left": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 40, 2, 0x00A30FF0, 108
    ),
    "AotG Health Gem": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 50, 1, 0x00A31DF4, 109
    ),
    "RoW Health Gem - Right Path Behind Vines": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 60, 1, 0x00A2FC08, 110
    ),
    "RoW Health Gem - Left Path Trap": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 60, 2, 0x00A2FB6C, 111
    ),
    "RoW Health Gem - Up Right Path Near Key": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 60, 1, 0x00A2FBA0, 112
    ),
    "Dam Health Gem - Behind Shadow Gate After Hero Orc": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 80, 2, 0x00A32718, 113
    ),
    "Dam Health Gem - Behind Left Shadow Gate": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 80, 1, 0x00A32884, 114
    ),
    "Destroyer Health Gem - Right Arm": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 90, 2, 0x00A333E4, 115
    ),
    "Destroyer Health Gem - Left Arm": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 90, 1, 0x00A3351C, 116
    ),
    "BL Health Gem - Before Third Ring": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 100, 1, 0x00A32BF8, 117
    ),
    "BL Health Gem - Elite": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 100, 1, 0x00A32C2C, 118
    ),
    "FI Health Gem - Big Bonus Island": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 110, 1, 0x00A33724, 119
    ),
    "FI Health Gem - Hero Grublin Elite Island": DotDLocationData(
        DotDLocationType.HEALTH_GEM, 110, 2, 0x00A32064, 120
    ),
    "Catacombs Mana Gem": DotDLocationData(
        DotDLocationType.MANA_GEM, 10, 3, 0x00A2F2E4, 201
    ),
    "TF Mana Gem - Near Crystals": DotDLocationData(
        DotDLocationType.MANA_GEM, 20, 1, 0x00A2F450, 202
    ),
    "TF Mana Gem - Before Wind Tunnel": DotDLocationData(
        DotDLocationType.MANA_GEM, 20, 1, 0x00A2EF3C, 203
    ),
    "VoA Mana Gem - Behind Gate": DotDLocationData(
        DotDLocationType.MANA_GEM, 30, 1, 0x00A31BEC, 204
    ),
    "VoA Mana Gem - Near Hermit": DotDLocationData(
        DotDLocationType.MANA_GEM, 30, 2, 0x00A31BB8, 205
    ),
    "VoA Mana Gem - Island": DotDLocationData(
        DotDLocationType.MANA_GEM, 30, 1, 0x00A31B1C, 206
    ),
    "DC Mana Gem - Near Pool Wheel": DotDLocationData(
        DotDLocationType.MANA_GEM, 40, 1, 0x00A31128, 207
    ),
    "DC Mana Gem - Ramparts Right": DotDLocationData(
        DotDLocationType.MANA_GEM, 40, 2, 0x00A30FBC, 208
    ),
    "AotG Mana Gem": DotDLocationData(
        DotDLocationType.MANA_GEM, 50, 2, 0x00A31F60, 209
    ),
    "RoW Mana Gem - Up Right Path After Falling Stones": DotDLocationData(
        DotDLocationType.MANA_GEM, 60, 1, 0x00A2FBD4, 210
    ),
    "RoW Mana Gem - Left Path Behind Vines": DotDLocationData(
        DotDLocationType.MANA_GEM, 60, 2, 0x00A2FB38, 211
    ),
    "RoW Mana Gem - Up Left Path Behind Shadow Gate": DotDLocationData(
        DotDLocationType.MANA_GEM, 60, 2, 0x00A2FB04, 212
    ),
    "Dam Mana Gem - Wooden Platform": DotDLocationData(
        DotDLocationType.MANA_GEM, 80, 1, 0x00A32648, 213
    ),
    "Dam Mana Gem - Behind Earth Wall": DotDLocationData(
        DotDLocationType.MANA_GEM, 80, 2, 0x00A326E4, 214
    ),
    "Destroyer Mana Gem - Right Arm": DotDLocationData(
        DotDLocationType.MANA_GEM, 90, 2, 0x00A3344C, 215
    ),
    "Destroyer Mana Gem - Mouth": DotDLocationData(
        DotDLocationType.MANA_GEM, 90, 3, 0x00A317A8, 216
    ),
    "BL Mana Gem - Under Bridge": DotDLocationData(
        DotDLocationType.MANA_GEM, 100, 2, 0x00A3392C, 217
    ),
    "BL Mana Gem - Hero Orc": DotDLocationData(
        DotDLocationType.MANA_GEM, 100, 1, 0x00A32C60, 218
    ),
    "BL Mana Gem - Under Last Ring Area": DotDLocationData(
        DotDLocationType.MANA_GEM, 100, 2, 0x00A33960, 219
    ),
    "FI Mana Gem": DotDLocationData(
        DotDLocationType.MANA_GEM, 110, 1, 0x00A32A8C, 220
    ),
    "Catacombs Elite": DotDLocationData(
        DotDLocationType.ELITE, 10, 3, 0x00A3052C, 301
    ),
    "TF Elite": DotDLocationData(
        DotDLocationType.ELITE, 20, 1, 0x00A2ED00, 302
    ),
    "VoA Elite": DotDLocationData(
        DotDLocationType.ELITE, 30, 1, 0x00A319E4, 303
    ),
    "RoW Elite": DotDLocationData(
        DotDLocationType.ELITE, 60, 0, 0x00A2F484, 304
    ),
    "Dam Elite": DotDLocationData(
        DotDLocationType.ELITE, 80, 2, 0x00A325E0, 305
    ),
    "BL Elite": DotDLocationData(
        DotDLocationType.ELITE, 100, 1, 0x00A3407C, 306
    ),
    "FI Elite - Wyvern": DotDLocationData(
        DotDLocationType.ELITE, 110, 1, 0x00A3337C, 307
    ),
    "FI Elite - Hero Grublin": DotDLocationData(
        DotDLocationType.ELITE, 110, 2, 0x00A319B0, 308
    ),
    "TF Armor Chest - Behind Vines": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 20, 1, 0x00A2F040, 401
    ),
    "TF Armor Chest - Near Elite": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 20, 1, 0x00A2F00C, 402
    ),
    "VoA Armor Chest - Above Meadow Cave": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 30, 1, 0x00A31C54, 403
    ),
    "VoA Armor Chest - Meadow": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 30, 3, 0x00A31C88, 404
    ),
    "VoA Armor Chest - Big Waterfall": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 30, 1, 0x00A31CBC, 405
    ),
    "VoA Armor Chest - Hermit": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 30, 2, 0x00A32D30, 406
    ),
    "DC Armor Chest - Behind Top Shadow Gate Near Fire": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 40, 1, 0x00A310C0, 407
    ),
    "DC Armor Chest - Near Second Save Point": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 40, 0, 0x00A3108C, 408
    ),
    "DC Armor Chest - Troll": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 40, 3, 0x00A30F88, 409
    ),
    "AotG Armor Chest": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 50, 0, 0x00A31E28, 410
    ),
    "RoW Armor Chest - Up Right Path Under Earth Slab": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 60, 1, 0x00A2FAD0, 411
    ),
    "RoW Armor Chest - Left Path Near Key": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 60, 2, 0x00A2FA9C, 412
    ),
    "Dam Armor Chest - Right Pillar": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 80, 1, 0x00A32578, 413
    ),
    "Dam Armor Chest - Hero Orc": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 80, 2, 0x00A32614, 414
    ),
    "Destroyer Armor Chest - Right Arm": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 90, 2, 0x00A33480, 415
    ),
    "Destroyer Armor Chest - Torso": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 90, 1, 0x00A334E8, 416
    ),
    "BL Armor Chest - Orcs": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 100, 1, 0x00A33EA8, 417
    ),
    "BL Armor Chest - Behind Dark Crystal": DotDLocationData(
        DotDLocationType.ARMOR_CHEST, 100, 2, 0x00A34180, 418
    ),
    "The Catacombs Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 10, 4, 0x009FECD3, 501
    ),
    "Twilight Falls Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 20, 1, 0x009FECD4, 502
    ),
    "Valley of Avalar Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 30, 1, 0x009FECD5, 503
    ),
    "Dragon City Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 40, 3, 0x009FECD6, 504
    ),
    "Attack of the Golem Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 50, 4, 0x009FECD7, 505
    ),
    "Ruins of Warfang Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 60, 0, 0x009FECD8, 506
    ),
    "The Dam Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 80, 2, 0x009FECDA, 507
    ),
    "The Destroyer Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 90, 3, 0x009FECDB, 508
    ),
    "Burned Lands Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 100, 2, 0x009FECDC, 509
    ),
    "Floating Islands Cleared": DotDLocationData(
        DotDLocationType.LEVEL_CLEAR, 110, 2, 0x009FECDD, 510
    ),
    # "Spyro Gallery Unlock": DotDLocationData(
    #    DotDLocationType.GALLERY, 00, 0, 0x009FECDF, 601
    #),
    # "Cynder Gallery Unlock": DotDLocationData(
    #    DotDLocationType.GALLERY, 00, 0, 0x009FECE0, 602
    #),
    "Alliance Gallery Unlock": DotDLocationData(
        DotDLocationType.GALLERY, 00, 0, 0x009FECE1, 603
    ),
    "Scenery Gallery Unlock": DotDLocationData(
        DotDLocationType.GALLERY, 00, 0, 0x009FECE3, 604
    ),
    "Objective Complete - Reach the Enchanted Forest": DotDLocationData(
        DotDLocationType.OBJECTIVE, 20, 1, 0x00A618D0, 701
    ),
    "Objective Complete - Save the Cheetah Village": DotDLocationData(
        DotDLocationType.OBJECTIVE, 30, 1, 0x00A76400, 702
    ),
    "Objective Complete - Find Meadow": DotDLocationData(
        DotDLocationType.OBJECTIVE, 30, 3, 0x00A76402, 703
    ),
    "Objective Complete - Find the Hermit": DotDLocationData(
        DotDLocationType.OBJECTIVE, 30, 2, 0x00A76403, 704
    ),
    "Objective Complete - Find the Supply Cave": DotDLocationData(
        DotDLocationType.OBJECTIVE, 30, 1, 0x00A76404, 705
    ),
    "Objective Complete - Find the Raft": DotDLocationData(
        DotDLocationType.OBJECTIVE, 30, 1, 0x00A76406, 706
    ),
    "Objective Complete - Bring the Raft to Meadow": DotDLocationData(
        DotDLocationType.OBJECTIVE, 30, 1, 0x00A76407, 707
    ),
    "Objective Complete - Extinguish the Fire": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 1, 0x00A76420, 708
    ),
    "Objective Complete - Fill the Pool with Water": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 1, 0x00A76421, 709
    ),
    "Objective Complete - Find a Bucket": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 1, 0x00A76422, 710
    ),
    "Objective Complete - Protect the Catapult": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 2, 0x00A76423, 711
    ),
    "Objective Complete - Destroy the Siege Tower (first)": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 2, 0x00A76424, 712
    ),
    "Objective Complete - Escort the Artillery Mole to the Catapult": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 2, 0x00A76425, 713
    ),
    "Objective Complete - Destroy the Siege Tower (second)": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 2, 0x00A76426, 714
    ),
    "Objective Complete - Destroy the last two Siege Towers": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 2, 0x00A76427, 715
    ),
    "Objective Complete - Close the City Gates": DotDLocationData(
        DotDLocationType.OBJECTIVE, 40, 2, 0x00A76428, 716
    ),
    "Objective Complete - Open the Gates to the Ruins of Warfang": DotDLocationData(
        DotDLocationType.OBJECTIVE, 60, 0, 0x00A734D0, 717
    ),
    "Objective Complete - Open the Floodgates to the Dam": DotDLocationData(
        DotDLocationType.OBJECTIVE, 80, 1, 0x00A77AB1, 718
    ),
    "Objective Complete - Open the Main Floodgate": DotDLocationData(
        DotDLocationType.OBJECTIVE, 80, 2, 0x00A77AB3, 719
    ),
    "Objective Complete - Destroy all the crystals of the Destroyer": DotDLocationData(
        DotDLocationType.OBJECTIVE, 90, 3, 0x00A77AD0, 720
    ),
    "Objective Complete - Reach the Volcano": DotDLocationData(
        DotDLocationType.OBJECTIVE, 100, 2, 0x00A77AF1, 721
    ),
    "Objective Complete - Torches Lit 8/8": DotDLocationData(
        DotDLocationType.OBJECTIVE, 110, 1, 0x00A77B12, 722
    ),
}

# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
class DotDLocation(Location):
    game = "The Legend of Spyro: Dawn of the Dragon"

# Let's make one more helper method before we begin actually creating locations.
# Later on in the code, we'll want specific subsections of LOCATION_NAME_TO_ID.
# To reduce the chance of copy-paste errors writing something like {"Chest": LOCATION_NAME_TO_ID["Chest"]},
# let's make a helper method that takes a list of location names and returns them as a dict with their IDs.
# Note: There is a minor typing quirk here. Soem functions want location addresses to be an "int | None",
# so, while our function here only ever returns dict[str, int], we annotate it as dict[str, int | None].
def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_TABLE[location_name].id for location_name in location_names}

def create_all_locations(world: DotDWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: DotDWorld) -> None:
    # Finally, we need to put the Locations ("checks") into their regions.
    # Once again, before we do anything, we can grab our regions we created by using world.get_region()
    gallery = world.get_region("Gallery")
    catacombs = world.get_region("Catacombs")
    twilight_falls = world.get_region("Twilight Falls")
    valley_of_avalar = world.get_region("Valley of Avalar")
    dragon_city = world.get_region("Dragon City")
    attack_of_the_golem = world.get_region("Attack of the Golem")
    ruins_of_warfang = world.get_region("Ruins of Warfang")
    the_dam = world.get_region("The Dam")
    the_destroyer = world.get_region("The Destroyer")
    burned_lands = world.get_region("Burned Lands")
    floating_islands = world.get_region("Floating Islands")
    malefors_lair = world.get_region("Malefor's Lair")

    # We can add locations to region by simply using the region.add_locations_helper.
    # For this, you need to have a dict of location names to their IDs (i.e. a subset of location_name_to_id)
    # Aha! So that's why we made that "get_location_names_with_ids" helper method earlier.
    # You also ened to pass your overridden Location class.
    gallery_locations = get_location_names_with_ids(
        [
            # "Spyro Gallery Unlock",
            # "Cynder Gallery Unlock",
            "Alliance Gallery Unlock",
            "Scenery Gallery Unlock"
        ]
    )

    # NOTE: Top-level locations should only contain locations that do not
    # require any additional logic to access beyond having access to the chapter itself
    catacombs_locations = get_location_names_with_ids(
        [
            # Every location in Catacombs is blocked by at least the first set of vines
        ]
    )

    twilight_falls_locations = get_location_names_with_ids(
        [
            "TF Blue Gem - In Waterfall",
            "TF Blue Gem - Bottom of Waterfall",
            "TF Blue Gem - Near Save Point",
            "TF Blue Gem - Before Wind Tunnel",
            "TF Blue Gem - Hero Grublin",
            "TF Mana Gem - Near Crystals",
            "TF Mana Gem - Before Wind Tunnel",
            "TF Armor Chest - Near Elite",
            "TF Elite",
            # "TF Blue Gem - Behind Vines" and "TF Armor Chest - Behind Vines"
            # now live in TF Beyond Vines.
            # 
            # "TF Health Gem", "TF Blue Gem - End of Level",
            # "Twilight Falls Cleared", and "Objective Complete - Reach the Enchanted Forest"
            # now live in TF End of Level.
        ]
    )

    valley_of_avalar_locations = get_location_names_with_ids(
        [
            "VoA Blue Gem - Cheetah Village",
            "Objective Complete - Save the Cheetah Village"
            # All other locations handled by subregions, as you cannot leave the Cheetah Village until it is saved
        ]
    )

    dragon_city_locations = get_location_names_with_ids(
        [
            "DC Blue Gem - Above Fire",
            "DC Blue Gem - Near Torches Gate",
            "DC Blue Gem - First Save Point",
            "DC Health Gem - Behind Bottom Shadow Gate Near Fire",
            "DC Health Gem - Torches",
            "DC Mana Gem - Near Pool Wheel",
            "DC Armor Chest - Behind Top Shadow Gate Near Fire",
            "Objective Complete - Extinguish the Fire",
            "Objective Complete - Fill the Pool with Water",
            "Objective Complete - Find a Bucket"
        ]
    )

    attack_of_the_golem_locations = get_location_names_with_ids(
        [
            "AotG Health Gem",
            "AotG Mana Gem",
            "AotG Armor Chest",
            "Attack of the Golem Cleared"
        ]
    )

    ruins_of_warfang_locations = get_location_names_with_ids(
        [
            "RoW Blue Gem - Bridge Left",
            "RoW Blue Gem - Bridge Right",
            "RoW Blue Gem - Right Path Near Malefor Mural",
            "RoW Blue Gem - Right Path Between Malefor Mural and Lever",
            "RoW Blue Gem - Right Path Near Lever",
            "RoW Blue Gem - Right Path Near Tuning Forks",
            "RoW Blue Gem - Left Path Small Pillar",
            "RoW Blue Gem - Left Path Long Platform",
            "RoW Blue Gem - Left Path Round Platform",
            "RoW Blue Gem - Left Path Platform Under Trap",
            "RoW Health Gem - Right Path Behind Vines",
            "RoW Mana Gem - Left Path Behind Vines",
            "RoW Armor Chest - Left Path Near Key",
            "RoW Elite"
        ]
    )

    the_dam_locations = get_location_names_with_ids(
        [
            "Dam Blue Gem - Middle",
            "Dam Health Gem - Behind Left Shadow Gate",
            "Dam Mana Gem - Wooden Platform",
        ]
    )

    the_destroyer_locations = get_location_names_with_ids(
        [
            "Destroyer Blue Gem - Left Arm",
            "Destroyer Blue Gem - Hip Near Enemies",
            "Destroyer Blue Gem - Hip Near Dark Crystal",
            "Destroyer Blue Gem - Right Wrist Left",
            "Destroyer Blue Gem - Right Wrist Right",
            "Destroyer Health Gem - Left Arm",
            "Destroyer Armor Chest - Torso"
        ]
    )

    burned_lands_locations = get_location_names_with_ids(
        [
            "BL Blue Gem - Before Third Ring Left",
            "BL Blue Gem - Before Third Ring Middle",
            "BL Blue Gem - Before Third Ring Right",
            "BL Blue Gem - After Third Ring",
            "BL Health Gem - Before Third Ring",
            "BL Health Gem - Elite",
            "BL Mana Gem - Hero Orc",
            "BL Mana Gem - Under Last Ring Area",
            "BL Armor Chest - Orcs",
            "BL Armor Chest - Behind Dark Crystal",
            "BL Elite"
        ]
    )

    floating_islands_locations = get_location_names_with_ids(
        [
            "FI Blue Gem - Hero Grublins",
            "FI Blue Gem - Above Doors",
            "FI Blue Gem - Big Island Near Doors",
            "FI Blue Gem - Small Island Near Torch",
            "FI Blue Gem - Big Bonus Island Middle",
            "FI Blue Gem - Big Bonus Island Left",
            "FI Blue Gem - Big Bonus Island Right",
            "FI Blue Gem - Big Bonus Island Top",
            "FI Blue Gem - Big Bonus Island Ground",
            "FI Blue Gem - Torch Island Near Mana Gem",
            "FI Blue Gem - Lower Save Point Island Near Torch",
            "FI Blue Gem - Lower Save Point Island",
            "FI Blue Gem - Wyvern Elite Island",
            "FI Blue Gem - Small Island Behind Wyvern Elite",
            "FI Health Gem - Big Bonus Island",
            "FI Mana Gem",
            "Objective Complete - Torches Lit 8/8"
        ]
    )

    gallery.add_locations(gallery_locations, DotDLocation)

    # Place sub-region locations using the dicts from regions.py
    catacombs.add_locations(catacombs_locations, DotDLocation)
    place_subregion_locations(world, CATACOMBS_SUBREGION_LOCATIONS)

    twilight_falls.add_locations(twilight_falls_locations, DotDLocation)
    place_subregion_locations(world, TWILIGHT_FALLS_SUBREGION_LOCATIONS)

    valley_of_avalar.add_locations(valley_of_avalar_locations, DotDLocation)
    place_subregion_locations(world, VALLEY_OF_AVALAR_SUBREGION_LOCATIONS)

    dragon_city.add_locations(dragon_city_locations, DotDLocation)
    place_subregion_locations(world, DRAGON_CITY_SUBREGION_LOCATIONS)

    attack_of_the_golem.add_locations(attack_of_the_golem_locations, DotDLocation)

    ruins_of_warfang.add_locations(ruins_of_warfang_locations, DotDLocation)
    place_subregion_locations(world, RUINS_OF_WARFANG_SUBREGION_LOCATIONS)

    the_dam.add_locations(the_dam_locations, DotDLocation)
    place_subregion_locations(world, THE_DAM_SUBREGION_LOCATIONS)

    the_destroyer.add_locations(the_destroyer_locations, DotDLocation)
    place_subregion_locations(world, THE_DESTROYER_SUBREGION_LOCATIONS)

    burned_lands.add_locations(burned_lands_locations, DotDLocation)
    place_subregion_locations(world, BURNED_LANDS_SUBREGION_LOCATIONS)

    floating_islands.add_locations(floating_islands_locations, DotDLocation)
    place_subregion_locations(world, FLOATING_ISLANDS_SUBREGION_LOCATIONS)
    

def create_events(world: DotDWorld) -> None:
    from worlds.generic.Rules import set_rule, add_rule

    # Determine Goal
    malefors_lair = world.get_region("Malefor's Lair")
    menu = world.get_region("Menu")
    goal = world.options.goal_condition.current_key
    needs_malefor = world.options.always_defeat_malefor.value


    if goal == "defeat_malefor" or needs_malefor:
        victory_location = DotDLocation(world.player, "Defeat Malefor", None, malefors_lair)
    elif goal == "elite_hunter":
        victory_location = DotDLocation(world.player, "Hunt Elites", None, menu)
    elif goal == "clear_chapters":
        victory_location = DotDLocation(world.player, "Clear Chapters", None, menu)

    victory_location.place_locked_item(
        DotDItem("Victory", ItemClassification.progression, None, world.player)
    )
    

    player = world.player
    fury_option = world.options.learn_fury.current_key

    # Set victory location rules based on goal
    if goal == "defeat_malefor" or needs_malefor:
        # Fury is required to defeat Malefor
        if fury_option == "both_together":
            set_rule(victory_location,
                lambda state: state.has("Dragon's Fury", player))
        elif fury_option == "both_separate":
            # Either dragon alone can build an entire fury bar, so either fury item is sufficient
            set_rule(victory_location,
                lambda state: state.has("Spyro's Fury", player) and state.has("Cynder's Fury", player))
        elif fury_option == "spyro":
            set_rule(victory_location,
                lambda state: state.has("Spyro's Fury", player))
        elif fury_option == "cynder":
            set_rule(victory_location,
                lambda state: state.has("Cynder's Fury", player))
        # else: no rule required. Both dragons can automatically build fury
    
    if goal == "elite_hunter":
        # Set up event locations on each Elite enemy
        # That is, successfully checking the location acquires an "Elite Mask" item behind the scenes
        # This "Elite Mask" is not shuffleable via AP and does not take up an item slot in the pool afaik

        elite_location_names = [
            "Catacombs Elite",
            "TF Elite",
            "VoA Elite",
            "RoW Elite",
            "Dam Elite",
            "BL Elite",
            "FI Elite - Wyvern",
            "FI Elite - Hero Grublin"
        ]

        for name in elite_location_names:
            # Deep copy each elite AP Location data into new event locations
            # This has to be done so that the Elite still sends an item in the item pool
            # ... but also makes the generation take into account their defeat as well!
            regular_location = world.get_location(name)

            event_location = DotDLocation(world.player, regular_location.name+"_EV", None, regular_location.parent_region)
            event_location.access_rule = regular_location.access_rule

            event_location.place_locked_item(DotDItem("Elite Mask", ItemClassification.progression, None, world.player))

            # DID YOU KNOW THAT SETTING THE PARENT REGION DOESN'T ACTUALLY MAKE THE LOCATION PART OF THE REGION???
            regular_location.parent_region.locations.append(event_location)
        
        
        # Add to goal requirements
        # add_rule here instead of set_rule because if the goal doesn't require malefor its rules will be empty,
        # but otherwise, if malefor is needed, it won't completely overwrite it either.
        add_rule(victory_location,
                lambda state: state.count("Elite Mask", player) >= world.options.elite_hunter_threshold.value)
        
    elif goal == "clear_chapters":
        # For explanations of things, see the comments in the `if goal == "elite_hunter"` section
        chapter_clear_location_names = [
            "The Catacombs Cleared",
            "Twilight Falls Cleared",
            "Valley of Avalar Cleared",
            "Dragon City Cleared",
            "Attack of the Golem Cleared",
            "Ruins of Warfang Cleared",
            "The Dam Cleared",
            "The Destroyer Cleared",
            "Burned Lands Cleared",
            "Floating Islands Cleared"
        ]

        for name in chapter_clear_location_names:
            regular_location = world.get_location(name)

            event_location = DotDLocation(world.player, regular_location.name+"_EV", None, regular_location.parent_region)
            event_location.access_rule = regular_location.access_rule

            event_location.place_locked_item(DotDItem("Chapter Clear", ItemClassification.progression, None, world.player))

            regular_location.parent_region.locations.append(event_location)

        # Add to goal requirements
        # add_rule here instead of set_rule because if the goal doesn't require Malefor its rules will be empty,
        # but otherwise, if malefor is needed, it won't completely overwrite it either.
        add_rule(victory_location,
                lambda state: state.count("Chapter Clear", player) >= world.options.clear_chapters_threshold.value)
            
    
    if needs_malefor or goal == "defeat_malefor":
        malefors_lair.locations.append(victory_location)
    else:
        menu.locations.append(victory_location)


def place_subregion_locations(world: DotDWorld, subregion_map: dict[str, list[str]]) -> None:
    for region_name, location_names in subregion_map.items():
        region = world.get_region(region_name)
        region.add_locations(get_location_names_with_ids(location_names), DotDLocation)