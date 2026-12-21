
import numpy as np
import pandas as pd

# Make our results reproducible
np.random.seed(42)

# Number of readings
normal_samples = 800
abnormal_samples = 200

# Generate normal machine readings
normal_temperature = np.random.normal(45, 5, normal_samples)
normal_vibration = np.random.normal(2.5, 0.6, normal_samples)

# Generate abnormal machine readings
abnormal_temperature = np.random.normal(70, 8, abnormal_samples)
abnormal_vibration = np.random.normal(7, 1.5, abnormal_samples)

# Combine the readings
temperature = np.concatenate([
    normal_temperature,
    abnormal_temperature
])

vibration = np.concatenate([
    normal_vibration,
    abnormal_vibration
])

# Assign labels
condition = np.concatenate([
    np.zeros(normal_samples),
    np.ones(abnormal_samples)
])

# Create a dataset
data = pd.DataFrame({
    "temperature": temperature,
    "vibration": vibration,
    "condition": condition
})

# Shuffle the dataset
data = data.sample(frac=1, random_state=42).reset_index(drop=True)

# Save the dataset
data.to_csv("sensor_readings.csv", index=False)

print("Dataset generated successfully!")
print(data.head(10))
print("\nDataset information:")
print(data.info())
print("\nCondition distribution:")
print(data["condition"].value_counts())
