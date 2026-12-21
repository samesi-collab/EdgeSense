import subprocess
import joblib
import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load the trained Python model
model = joblib.load(
    BASE_DIR / "models" / "edgesense_model.joblib"
)

# Locate the C++ executable
cpp_program = BASE_DIR / "cpp" / "edgesense_predict.exe"

# Generate 30 test readings
rng = np.random.default_rng(42)

temperatures = rng.uniform(20, 100, 30)
vibrations = rng.uniform(0, 10, 30)

test_data = pd.DataFrame({
    "temperature": temperatures,
    "vibration": vibrations
})

# Get Python predictions
python_predictions = model.predict(test_data)

correct = 0
total = len(test_data)

print("EDGESENSE: PYTHON vs C++ COMPARISON")
print("-" * 50)

for i, reading in test_data.iterrows():

    temperature = reading["temperature"]
    vibration = reading["vibration"]

    # Run the C++ executable
    result = subprocess.run(
        [
            str(cpp_program),
            str(temperature),
            str(vibration)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    cpp_prediction = result.stdout.strip()

    # Convert Python prediction to a readable label
    python_prediction = (
        "ABNORMAL" if python_predictions[i] == 1
        else "NORMAL"
    )

    # Compare both predictions
    if python_prediction == cpp_prediction:
        correct += 1
    else:
        print("MISMATCH FOUND!")
        print("Temperature:", temperature)
        print("Vibration:", vibration)
        print("Python:", python_prediction)
        print("C++:", cpp_prediction)

print("\nCOMPARISON RESULTS")
print("-" * 50)
print("Total readings:", total)
print("Matching predictions:", correct)
print("Mismatches:", total - correct)

print(
    "Agreement:",
    round((correct / total) * 100, 2),
    "%"
)