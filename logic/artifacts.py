
import json
from pathlib import Path

ARTIFACTS_PATH = (
    Path(__file__).resolve().parent.parent
    / "genshin-db"
    / "src"
    / "data"
    / "Russian"
    / "artifacts"
)


def get_all_artifacts():
    artifacts = []

    for file in ARTIFACTS_PATH.glob("*.json"):
        with open(file, "r", encoding="utf-8") as f:
            artifact = json.load(f)

        artifacts.append(artifact)

    return artifacts


def get_artifact(name):
    artifacts = get_all_artifacts()

    for artifact in artifacts:
        if artifact["name"].lower() == name.lower():
            return artifact

    return None



def filter_artifacts(rarity=None, sort_by="name"):
    artifacts = get_all_artifacts()
    filtered_artifacts = []

    for artifact in artifacts:

        if rarity is not None:
            if rarity not in artifact["rarityList"]:
                continue

        filtered_artifacts.append(artifact)

    if sort_by == "name":
        return sorted(
            filtered_artifacts,
            key=lambda artifact: artifact["name"]
        )

    return filtered_artifacts




def filter_artifact_pieces(piece_type=None):
    artifacts = get_all_artifacts()
    pieces = []

    for artifact in artifacts:

        for piece_key in ["flower", "plume", "sands", "goblet", "circlet"]:

            if piece_key not in artifact:
                continue

            piece = artifact[piece_key]

            if piece_type is not None:
                if piece["relicText"] != piece_type:
                    continue

            pieces.append({
                "name": piece["name"],
                "type": piece["relicText"],
                "description": piece["description"],
                "set_name": artifact["name"]
            })

    return pieces

