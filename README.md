# Smart Plant Watering System

CCS4340 Machine Learning, Group 9 (Kernel Crew)

| Member             | ID             | Model             |
| ------------------ | -------------- | ----------------- |
| Tharuka Prabathiya | CIT-24-01-0279 | Linear Regression |
| Dimalsha Kinkini   | [full ID]      | [model]           |
| Denuri Vilara      | [full ID]      | [model]           |

## Problem

Plants are often watered too late or too much. We predict the lowest soil
moisture in the next 6 hours, then decide whether to water.
Category: supervised learning (regression).

## Dataset

Tomato field sensors, Parma, Italy, 2023-2025. 11 CSV files, about 197 MB.
Source: https://data.mendeley.com/datasets/h8sfcf9487 (CC BY 4.0).
Download instructions are in `data/README.md`.

## Step beyond

Cost-sensitive early warnings: we add a safety margin because missing a dry
period is worse than a false alarm. [Confirm with the group]

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

- Notebook: open `notebooks/01_explore.ipynb` and click Run All
- Demo: `streamlit run app/app.py`

## Results (validation set)

| Model                | MAE   | RMSE  | R2    |
| -------------------- | ----- | ----- | ----- |
| Baseline (no change) | 0.665 | 1.400 | 0.922 |
| Linear Regression    | 0.640 | 1.000 | 0.960 |
| [Kinkini's model]    |       |       |       |
| [Denuri's model]     |       |       |       |
