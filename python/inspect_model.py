import joblib
from pathlib import Path
from sklearn.tree import export_text

BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(
    BASE_DIR / "models" / "edgesense_model.joblib"
)

rules = export_text(
    model,
    feature_names=list(model.feature_names_in_)
)

print("EDGESENSE - LEARNED DECISION RULES")
print("-" * 40)
print(rules)