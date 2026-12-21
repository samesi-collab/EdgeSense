import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(
    BASE_DIR / "models" / "edgesense_model.joblib"
)

tree = model.tree_
features = model.feature_names_in_

print("EXACT DECISION TREE THRESHOLDS")
print("-" * 40)

for node in range(tree.node_count):
    feature_index = tree.feature[node]

    # Leaf nodes do not have a splitting feature
    if feature_index >= 0:
        feature_name = features[feature_index]
        threshold = tree.threshold[node]

        print(f"{feature_name} <= {threshold:.17g}")
        