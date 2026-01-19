# Time Series Project — UCI Household Power Consumption (Anomaly Detection + Forecasting)

## Team
- **Gayathri Pamuluru** — Dataset selection, EDA, anomaly characterization, preprocessing baseline
- **Priya** — Forecasting/modeling + evaluation
- **Sushmita** — Anomaly detection + error analysis (false positives/false negatives)

## Dataset
- **Name:** Individual household electric power consumption (UCI Machine Learning Repository)
- **Link:** https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption

## Use case
Monitor and analyze household electricity consumption over time to:
1) understand typical consumption patterns,
2) forecast short-term demand, and
3) detect abnormal periods (data issues such as missing/blackout periods and/or unusual consumption behavior).

## Dataset description (what it represents)
The dataset contains **minute-level** measurements of electric power consumption in one household, over multiple years.

Typical columns (depending on version/preprocessing):
- `Global_active_power` (kW)
- `Global_reactive_power` (kW)
- `Voltage` (V)
- `Global_intensity` (A)
- `Sub_metering_1/2/3` (Wh)

Time index is built from the original `Date` + `Time` fields.

## Repository structure
```
.
├── README.md
├── requirements.txt
├── .gitignore
├── data/                      
├── figures/                   
├── notebooks/
│   ├── eda/
│   ├── modeling/
│   └── anomaly_detection/
├── src/                       
└── docs/                      
```

## Setup
```bash
python -m venv .venv
source .venv/bin/activate   # (Windows) .venv\\Scripts\\activate
pip install -r requirements.txt
```

## How to run
1. Start with EDA:
   - Open `notebooks/eda/UCI_Data_Analysis_V2.ipynb`
2. Modeling and anomaly detection notebooks will be added in their respective folders.

## Collaboration workflow (simple)
- Main branch: `main`
- Each member works in their own branch:
  - `Gayathri-eda`
  - `priya-modeling`
  - `sushmita-anomaly-detection`
- Use pull requests for merges.


