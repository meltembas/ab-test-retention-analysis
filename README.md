# A/B Testing & Statistical Analysis Framework (Cookie Cats Dataset)

## Overview
This repository contains a Data Science and Product pipeline demonstrating how to mathematically validate A/B Tests in a mobile game setting. Instead of relying on "gut feeling", this project aggregates the **real-world "Cookie Cats" dataset** (90,189 players) using **SQL** and validates significance using **SciPy (Chi-Square)**.

## Methodology
The experiment validates whether moving a game progression gate from Level 30 (Control) to Level 40 (Test) hurts or helps Day-7 player retention.

1. **Telemetry Ingestion** (`fetch_cookie_cats_dataset.py`): Downloads the raw CSV telemetry containing `userid`, `version`, `retention_1`, and `retention_7`.
2. **Aggregating with SQL** (`significance_test.py`): Uses an in-memory SQLite database to perform grouped analytical queries over the data, resulting in a live KPI dashboard.
3. **Statistical Validation**: Uses `scipy.stats.chi2_contingency` to measure the unlikelihood that the retention decrease was driven by random chance.

## Execution Results (Real World Data)
When analyzing the 90,189 real players, the A/B test yielded the following:
* **D7 Retention Drop**: Control (Gate at 30) was 19.02%. Test (Gate at 40) was 18.20%.
* **Statistical Conclusion**: P-Value = 0.00160. We reject the Null Hypothesis. Moving the gate to Level 40 definitively *hurt* retention. We must reject the product update and keep the gate at Level 30.

Read `REPORT.md` for the comprehensive Product write-up.

## How to Run
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 1. Fetch the Dataset
python fetch_cookie_cats_dataset.py

# 2. Extract Data via SQL & Calculate Significance
python significance_test.py
```
