
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Locate the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Load our dataset
data = pd.read_csv(BASE_DIR / "sensor_readings.csv")

print("EDGE SENSE - MODEL TRAINING")
print("-" * 40)

# 3. Check average readings by condition
print("\nAverage readings by condition:")
print(data.groupby("condition")[
    ["temperature", "vibration"]
].mean())

# 4. Separate input features and target
X = data[["temperature", "vibration"]]
y = data["condition"]

# 5. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

# 6. Create our decision tree model
model = DecisionTreeClassifier(
    max_depth=4,
    min_samples_leaf=5,
    random_state=42
)

# 7. Train the model
model.fit(X_train, y_train)

# 8. Make predictions
predictions = model.predict(X_test)

# 9. Evaluate model performance
accuracy = accuracy_score(y_test, predictions)

print("\nMODEL PERFORMANCE")
print("-" * 40)

print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Normal", "Abnormal"]
))

# 10. Examine feature importance
print("\nFEATURE IMPORTANCE:")
for feature, importance in zip(
    X.columns,
    model.feature_importances_
):
    print(feature, ":", round(importance, 4))

# 11. Save the trained model
model_dir = BASE_DIR / "models"
model_dir.mkdir(exist_ok=True)

model_path = model_dir / "edgesense_model.joblib"

joblib.dump(model, model_path)

print("\nModel saved successfully!")
print("Location:", model_path)
