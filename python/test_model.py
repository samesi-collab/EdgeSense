
import joblib
from pathlib import Path

# Locate the saved model
BASE_DIR = Path(__file__).resolve().parent.parent
model_path = BASE_DIR / "models" / "edgesense_model.joblib"

# Load the trained model
model = joblib.load(model_path)

print("EdgeSense model loaded successfully!")

# Test with new sensor readings
# Temperature = 75°C
# Vibration = 7.2 mm/s

import pandas as pd

new_reading = pd.DataFrame({
    "temperature": [75],
    "vibration": [7.2]
})

prediction = model.predict(new_reading)

if prediction[0] == 0:
    print("Machine condition: NORMAL")
else:
    print("Machine condition: ABNORMAL")
