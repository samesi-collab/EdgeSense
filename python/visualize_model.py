
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.tree import plot_tree

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset and trained model
data = pd.read_csv(BASE_DIR / "sensor_readings.csv")
model = joblib.load(BASE_DIR / "models" / "edgesense_model.joblib")

# Visualize the decision tree
plt.figure(figsize=(18, 10))

plot_tree(
    model,
    feature_names=["temperature", "vibration"],
    class_names=["Normal", "Abnormal"],
    filled=True,
    rounded=True,
    fontsize=9
)

plt.title("EdgeSense - Decision Tree Classifier")

plt.tight_layout()

# Save visualization
plt.savefig(BASE_DIR / "decision_tree.png", dpi=300)

plt.show()

print("Decision tree visualization completed!")
