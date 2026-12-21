
import pandas as pd
import matplotlib.pyplot as plt

# Load our dataset
data = pd.read_csv("sensor_readings.csv")

# Display basic information
print("DATASET OVERVIEW")
print(data.info())

# Calculate descriptive statistics
print("\nSTATISTICAL SUMMARY")
print(data.describe())

# Calculate averages for each condition
print("\nAVERAGES BY MACHINE CONDITION")

averages = data.groupby("condition")[
    ["temperature", "vibration"]
].mean()

print(averages)

# Count normal and abnormal readings
print("\nCONDITION COUNTS")
print(data["condition"].value_counts())

# Create a scatter plot
plt.figure(figsize=(9, 6))

normal = data[data["condition"] == 0]
abnormal = data[data["condition"] == 1]

plt.scatter(
    normal["temperature"],
    normal["vibration"],
    label="Normal",
    alpha=0.6
)

plt.scatter(
    abnormal["temperature"],
    abnormal["vibration"],
    label="Abnormal",
    alpha=0.6
)

plt.xlabel("Temperature (Celsius)")
plt.ylabel("Vibration (mm/s)")
plt.title("EdgeSense: Machine Condition Analysis")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("sensor_analysis.png")
plt.show()

print("\nAnalysis completed successfully!")
