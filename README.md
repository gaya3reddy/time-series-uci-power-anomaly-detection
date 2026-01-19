# Time Series Project — UCI Household Power Consumption (Anomaly Detection + Forecasting)

## Team
- **Ray (Gayathri Pamuluru)** — Dataset selection, EDA, anomaly characterization, preprocessing baseline, presentation (dataset section)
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

## What counts as an anomaly in this project
We treat anomalies as **time periods that deviate from expected data/behavior**. In this project, anomalies may include:
- **Missing data / blackout windows:** contiguous intervals with NaNs, especially full-day gaps
- **Partial missingness:** days with unusually low data coverage (e.g., only a small fraction of minutes present)
- **Value anomalies (optional):** extreme spikes/drops that are unlikely under normal consumption patterns

> Final anomaly taxonomy (and thresholds) should be aligned across the team so EDA, modeling, and detection use consistent definitions.

## Dataset statistics (to be filled from EDA)
Update these after running the EDA notebook:
- Total time span: `TBD`
- Sampling frequency: `TBD`
- % missing timestamps (minute-level): `TBD`
- # blackout days (100% missing): `TBD`
- % blackout days: `TBD`
- Other anomaly counts (if defined): `TBD`

## Deliverables mapping (who owns what)
- **README (this file):** all team members, Ray to maintain structure
- **EDA notebook:** `notebooks/eda/` (Ray)
- **Modeling notebook(s):** `notebooks/modeling/` (Priya)
- **Anomaly detection notebook(s):** `notebooks/anomaly_detection/` (Sushmita)
- **Slides:** `docs/` (team)

## Repository structure
```
.
├── README.md
├── requirements.txt
├── .gitignore
├── data/                      # not committed (raw/processed); keep small samples only
├── figures/                   # exported plots for slides/report
├── notebooks/
│   ├── eda/
│   ├── modeling/
│   └── anomaly_detection/
├── src/                       # optional reusable python modules
└── docs/                      # assignment instructions, notes, slides drafts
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
  - `ray-eda`
  - `priya-modeling`
  - `sushmita-anomaly`
- Use pull requests for merges.

## Notes
- Do **not** commit the full raw dataset to GitHub if it is large.
- Prefer a small sample file for debugging + a download/prep instruction for the full dataset.
