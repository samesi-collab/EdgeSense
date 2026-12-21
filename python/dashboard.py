
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "sensor_log.csv"

# Load sensor readings
data = pd.read_csv(LOG_FILE)

if data.empty:
    print("No sensor readings found.")
    exit()

# Convert timestamp into datetime
data["timestamp"] = pd.to_datetime(data["timestamp"])

# Calculate statistics
total = len(data)
normal = (data["status"] == "NORMAL").sum()
abnormal = (data["status"] == "ABNORMAL").sum()

print("=" * 45)
print("         EDGESENSE DASHBOARD")
print("=" * 45)

print("Total readings:", total)
print("Normal readings:", normal)
print("Abnormal readings:", abnormal)

print("\nAverage temperature:",
      round(data["temperature"].mean(), 2), "C")

print("Average vibration:",
      round(data["vibration"].mean(), 2), "mm/s")

print("\nAbnormal reading percentage:",
      round((abnormal / total) * 100, 2), "%")

# Create dashboard
fig, axes = plt.subplots(3, 1, figsize=(12, 12))

fig.suptitle(
    "EdgeSense - Machine Condition Monitoring",
    fontsize=16,
    fontweight="bold"
)

# Temperature chart
axes[0].plot(
    data["timestamp"],
    data["temperature"],
    marker="o",
    label="Temperature"
)

axes[0].axhline(
    y=62.329030990600586,
    linestyle="--",
    label="Model temperature threshold"
)

axes[0].set_title("Machine Temperature")
axes[0].set_ylabel("Temperature (C)")
axes[0].legend()
axes[0].grid(True)

# Vibration chart
axes[1].plot(
    data["timestamp"],
    data["vibration"],
    marker="o",
    label="Vibration"
)

axes[1].axhline(
    y=4.1191182136535645,
    linestyle="--",
    label="Model vibration threshold"
)

axes[1].set_title("Machine Vibration")
axes[1].set_ylabel("Vibration (mm/s)")
axes[1].legend()
axes[1].grid(True)

# Condition distribution
axes[2].bar(
    ["Normal", "Abnormal"],
    [normal, abnormal]
)

axes[2].set_title("Machine Condition Distribution")
axes[2].set_ylabel("Number of readings")

for i, value in enumerate([normal, abnormal]):
    axes[2].text(i, value, str(value), ha="center", va="bottom")

plt.tight_layout()

# Save dashboard
output = BASE_DIR / "edgesense_dashboard.png"
plt.savefig(output, dpi=300)

print("\nDashboard saved to:", output)

plt.show()
