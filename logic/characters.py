import json
from pathlib import Path
from natsort import natsorted


CHARACTERS_PATH = (
    Path(__file__).resolve().parent.parent
    / "genshin-db"
    / "src"
    / "data"
    / "Russian"
    / "characters"
)


def get_all_characters():
    characters = []

    for file in CHARACTERS_PATH.glob("*.json"):
        with open(file, "r", encoding="utf-8") as f:
            character = json.load(f)

        characters.append(character)

    return characters


def get_character(name):
    characters = get_all_characters()

    for character in characters:
        if character["name"].lower() == name.lower():
            return character

    return None


def find_cryo_characters():
    characters = get_all_characters()

    for character in characters:
        if character["elementText"] == "Крио":
            print(character["name"])


def filter_characters(
    element=None,
    weapon=None,
    rarity=None,
    region=None,
    gender=None,
    sort_by="name"
):
    characters = get_all_characters()

    filtered_characters = []

    for character in characters:

        if element is not None:
            if character["elementText"] != element:
                continue

        if weapon is not None:
            if character["weaponText"] != weapon:
                continue

        if rarity is not None:
            if character["rarity"] != rarity:
                continue

        if region is not None:
            if character["region"] != region:
                continue

        if gender is not None:
            if character["gender"] != gender:
                continue

        filtered_characters.append(character)

    if sort_by == "name":
        return natsorted(
            filtered_characters,
            key=lambda character: character["name"]
        )

    elif sort_by == "rarity":
        return sorted(
            filtered_characters,
            key=lambda character: character["rarity"],
            reverse=True
        )

    return filtered_characters