# EdgeSense — Embedded AI Predictive Maintenance Prototype

EdgeSense is a learning and research prototype that classifies simulated machine conditions from temperature and vibration readings. A decision-tree classifier is trained in Python, its learned rules are reproduced in C++, and simulated readings are logged for analysis.

> **Project status:** software prototype using synthetic data. No physical sensors or microcontroller are connected yet. The thresholds are learned from the synthetic dataset and are not industrial safety limits.

## What it demonstrates

- Generate a labelled sensor dataset with NumPy and Pandas.
- Explore sensor distributions and visualize the data.
- Train and evaluate a scikit-learn Decision Tree classifier.
- Inspect the learned decision rules and tree visualization.
- Reimplement the learned rules in C++.
- Compare Python and C++ predictions on the same test readings.
- Simulate sensor readings in C++, log them to CSV, and visualize the log with Python.

## Architecture

```mermaid
flowchart TD
    A[Synthetic temperature and vibration data] --> B[Python data analysis]
    B --> C[Decision Tree training]
    C --> D[Inspect learned thresholds]
    D --> E[C++ decision-rule implementation]
    E --> F[C++ sensor simulator]
    F --> G[sensor_log.csv]
    G --> H[Python dashboard]
    C --> I[Python vs C++ comparison]
    E --> I
```

## Repository structure

```text
EdgeSense/
├── cpp/
│   ├── main.cpp
│   ├── monitor.cpp
│   ├── predict.cpp
│   └── simulate.cpp
├── models/
│   └── edgesense_model.joblib
├── python/
│   ├── generate_data.py
│   ├── analyze_data.py
│   ├── train_model.py
│   ├── test_model.py
│   ├── visualize_model.py
│   ├── inspect_model.py
│   ├── get_threshold.py
│   ├── get_thresholds.py
│   ├── compare_models.py
│   └── dashboard.py
├── sensor_readings.csv
├── sensor_analysis.png
├── decision_tree.png
├── edgesense_dashboard.png
└── requirements.txt
```

## Technology

- **Python:** data generation, model training, evaluation and dashboard
- **NumPy / Pandas:** numerical and tabular data processing
- **scikit-learn:** Decision Tree classifier
- **Matplotlib:** visualizations
- **C++ / GCC (g++):** decision logic and sensor simulation

## Getting started

The commands below assume Windows PowerShell, Python, and a working `g++` compiler are installed.

### 1. Set up Python

From the repository root:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Generate and analyze the synthetic dataset

```powershell
python python/generate_data.py
python python/analyze_data.py
```

The generator creates `sensor_readings.csv` in the repository root. It contains 800 generated normal examples and 200 generated abnormal examples. The labels are synthetic and are defined by the distributions used in the generator.

### 3. Train and inspect the model

```powershell
python python/train_model.py
python python/visualize_model.py
python python/inspect_model.py
python python/get_thresholds.py
python python/test_model.py
```

Training saves the model to `models/edgesense_model.joblib`.

### 4. Compile and run the C++ programs

Run these from the repository root. Replace the compiler path if g++ is already on your PATH.

```powershell
g++ cpp/main.cpp -o cpp/edgesense.exe
.\cpp\edgesense.exe

g++ cpp/monitor.cpp -o cpp/edgesense_monitor.exe
.\cpp\edgesense_monitor.exe

g++ cpp/predict.cpp -o cpp/edgesense_predict.exe
.\cpp\edgesense_predict.exe 75 7.2

g++ cpp/simulate.cpp -o cpp/edgesense_simulator.exe
.\cpp\edgesense_simulator.exe
```

The simulator generates 20 readings and appends them to `sensor_log.csv`.

### 5. Compare Python and C++ predictions and view the dashboard

After compiling `edgesense_predict.exe` and generating `sensor_log.csv`:

```powershell
python python/compare_models.py
python python/dashboard.py
```

The comparison script tests agreement between the two implementations on 30 generated inputs. In the development run, all 30 predictions matched (100% implementation agreement). This checks that the C++ rules reproduce the Python model's outputs; it does **not** measure real-world fault-detection accuracy.

## Model rules learned in the current synthetic experiment

The trained tree learned these splits (thresholds shown to useful precision):

- If vibration is greater than approximately **4.1191 mm/s**, classify as **ABNORMAL**.
- Otherwise, if temperature is greater than approximately **62.3290 °C**, classify as **ABNORMAL**.
- Otherwise, classify as **NORMAL**.

These are dataset-specific model thresholds, not validated operating limits for any real machine.

## Visual results

### Decision tree

![EdgeSense decision tree](decision_tree.png)

### Sensor data exploration

![Sensor analysis](sensor_analysis.png)

### Monitoring dashboard

![EdgeSense monitoring dashboard](edgesense_dashboard.png)

## Limitations and next steps

Current limitations:
- Data is synthetic rather than collected from a physical machine.
- The current C++ program reproduces the decision tree's rules; it does not load the Python `.joblib` file directly.
- The prototype has not been deployed to an ESP32 or another embedded target.
- No real-world predictive-maintenance performance has been established.

Planned work:
1. Improve evaluation with held-out test metrics, confusion matrix and abnormal-class recall.
2. Refactor the C++ classifier so thresholds and tests are maintained consistently.
3. Add automated tests for boundary values and invalid sensor input.
4. Explore an ESP32-based prototype with suitable temperature and vibration sensors.
5. Collect real measurements and validate the model before making reliability claims.

## Author

Built by [samesi-collab](https://github.com/samesi-collab) as a hands-on embedded AI learning project.
