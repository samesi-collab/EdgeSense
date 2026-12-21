:::writing{variant="document" id="63821"}
# EdgeSense – Embedded AI Predictive Maintenance System

## Overview

EdgeSense is an experimental embedded AI predictive maintenance project designed to classify machine operating conditions using temperature and vibration readings.

The system uses a machine-learning decision tree trained in Python. Its learned decision rules are then implemented in C++ to demonstrate how a trained model can be transferred into a lightweight application suitable for further embedded deployment.

## Project Objectives

- Generate and analyze machine sensor datasets.
- Train a machine-learning model to classify machine conditions.
- Extract and understand learned decision-tree rules.
- Implement the learned decision logic in C++.
- Compare Python and C++ predictions.
- Simulate sensor readings and log them to CSV.
- Visualize machine condition trends.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation and machine learning |
| NumPy | Numerical operations |
| Pandas | Dataset processing |
| Scikit-learn | Decision-tree training |
| Matplotlib | Data visualization |
| C++ | Decision logic and sensor simulation |
| GCC/G++ | C++ compilation |

## System Architecture

1. Synthetic temperature and vibration readings are generated.
2. Python processes the dataset and trains a Decision Tree Classifier.
3. The learned decision rules are extracted.
4. Equivalent classification logic is implemented in C++.
5. Python and C++ predictions are compared.
6. C++ simulates incoming sensor readings and records them in CSV format.
7. Python visualizes the recorded sensor data.

## Model Information

The model uses two input features:

- Temperature (°C)
- Vibration (mm/s)

The target variable represents:

- `0`: Normal
- `1`: Abnormal

The trained decision tree learned the following rules:

- Vibration above approximately 4.1191 mm/s is classified as abnormal.
- Otherwise, temperature above approximately 62.3290°C is classified as abnormal.
- Other readings are classified as normal.

## Validation

The Python and C++ implementations were compared using 30 generated test readings.

- Total test readings: 30
- Matching predictions: 30
- Mismatches: 0
- Agreement: 100%

This measures consistency between the two implementations, not real-world predictive accuracy.

## Current Limitations

- The sensor dataset is synthetic.
- No physical sensors or microcontroller have been connected yet.
- The decision thresholds have not been validated using real industrial machinery.
- The system is currently a prototype, not a production-ready predictive maintenance solution.

## Future Development

- Connect an ESP32 microcontroller.
- Integrate temperature and vibration sensors.
- Implement real-time sensor acquisition.
- Explore lightweight model deployment and embedded optimization.
- Evaluate performance using real sensor measurements.

## Author

Developed as a personal embedded AI and machine-learning learning project.

:::