
import json
from pathlib import Path

WEAPONS_PATH = (
    Path(__file__).resolve().parent.parent
    / "genshin-db"
    / "src"
    / "data"
    / "Russian"
    / "weapons"
)


def get_all_weapons():
    weapons = []

    for file in WEAPONS_PATH.glob("*.json"):
        with open(file, "r", encoding="utf-8") as f:
            weapon = json.load(f)

        weapons.append(weapon)

    return weapons


def get_weapon(name):
    weapons = get_all_weapons()

    for weapon in weapons:
        if weapon["name"].lower() == name.lower():
            return weapon

    return None

def filter_weapons(
    weapon_type=None,
    rarity=None,
    stat=None,
    sort_by="name"
):
    weapons = get_all_weapons()
    filtered_weapons = []

    for weapon in weapons:

        if weapon_type is not None:
            if weapon["weaponText"] != weapon_type:
                continue

        if rarity is not None:
            if weapon["rarity"] != rarity:
                continue

        if stat is not None:
            if weapon["mainStatText"] != stat:
                continue

        filtered_weapons.append(weapon)

    if sort_by == "name":
        return sorted(
            filtered_weapons,
            key=lambda weapon: weapon["name"]
        )

    elif sort_by == "rarity":
        return sorted(
            filtered_weapons,
            key=lambda weapon: weapon["rarity"],
            reverse=True
        )

    return filtered_weapons

def get_weapon_types():
    weapons = get_all_weapons()

    weapon_types = set()

    for weapon in weapons:
        weapon_types.add(weapon["weaponText"])

    return sorted(weapon_types)