import json
import os
from pathlib import Path

def generate_placed_feature(y, xz_spread, feature_name, version="1.20"):
    """Template for `placed_feature` at set `y_level` w/ set `xz_spread`"""
    if version == "26.3":
        if xz_spread == 0:
            offset = {
                "type": "minecraft:offset",
                "x": 0,
                "y": 0,
                "z": 0
            }
        else:
            offset = {
                "type": "minecraft:offset",
                "x": {
                    "type": "minecraft:uniform",
                    "max_inclusive": int(xz_spread),
                    "min_inclusive": -int(xz_spread)
                },
                "y": 0,
                "z": {
                    "type": "minecraft:uniform",
                    "max_inclusive": int(xz_spread),
                    "min_inclusive": -int(xz_spread)
                }
            }
        return {
            "feature": feature_name,
            "placement": [
                {
                    "type": "minecraft:height_range",
                    "height": {
                        "absolute": int(y)
                    }
                },
                offset
            ]
        }
    else:
        return {
            "feature": feature_name,
            "placement": [
                {"type": "minecraft:height_range", "height": {"absolute": int(y)}},
                {
                    "type": "minecraft:random_offset",
                    "xz_spread": int(xz_spread),
                    "y_spread": int(0),
                },
            ],
        }

def generate_placed_features_for_range(
    layer_height, total_range, feature_name, xz_spreads=[0, 8], version="1.20"
):
    """Generates `placed_feature`s from the given whole range; layer_height comes from disk feature (+/-4 blocks)"""
    features = []
    min_y, max_y = total_range
    step = layer_height

    for xz_spread in xz_spreads:
        current_height = min_y + step / 2
        while current_height <= max_y:
            feature = generate_placed_feature(
                y=current_height, xz_spread=xz_spread, feature_name=feature_name, version=version
            )
            features.append(feature)
            current_height += step

    return features

def save_features_to_files(features, directory):
    """Save each feature to individual JSON files using naming convention xz{0/8}_y{height}."""
    files_created = []
    os.makedirs(directory, exist_ok=True)

    for feature in features:
        # Determine xz_spread
        p1 = feature["placement"][1]
        if p1["type"] == "minecraft:offset":
            if isinstance(p1["x"], dict):
                xz_spread = p1["x"]["max_inclusive"]
            else:
                xz_spread = p1["x"]
        else:
            xz_spread = p1["xz_spread"]

        height = feature["placement"][0]["height"]["absolute"]
        filename = f"xz{xz_spread}_y{height}.json"
        filepath = os.path.join(directory, filename)

        with open(filepath, "w") as f:
            json.dump(feature, f, indent=2)

        files_created.append(filename)

    print(f"Generated {len(files_created)} individual feature files in {directory}:")
    xz_0_count = len([f for f in files_created if f.startswith("xz0_")])
    xz_8_count = len([f for f in files_created if f.startswith("xz8_")])
    print(f"  - {xz_0_count} files with xz_spread=0")
    print(f"  - {xz_8_count} files with xz_spread=8")
    return files_created

if __name__ == "__main__":
    out_dir = Path(__file__).parent.parent.parent / "Overworldify" / "overlay_26_3" / "data" / "overworldify" / "worldgen" / "placed_feature"
    feats_26_3 = generate_placed_features_for_range(
        layer_height=8,
        total_range=(-64, 320),
        feature_name="overworldify:water_to_lava",
        version="26.3"
    )
    save_features_to_files(feats_26_3, str(out_dir))
