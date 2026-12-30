
# Air Quality Forecasting Under Limited Pollutant Availability and Temporal Distribution Shift

A machine learning study investigating next-day AQI forecasting, restricted pollutant availability, severe pollution detection, and temporal model robustness across five Indian cities.

## Project Overview

This project evaluates whether machine learning models can produce useful next-day AQI forecasts using fewer pollutant measurements and whether their forecasting performance remains robust under changing environmental distributions.

## Key Findings

- Analyzed 29,531 original dataset records.
- Constructed 8,640 usable forecasting observations.
- Trained nine machine learning configurations.
- Reducing pollutant types from five to three increased Histogram Gradient Boosting MAE by only 3.41% in 2019.
- All nine ML configurations outperformed persistence in 2019, but none outperformed persistence in 2020 according to aggregate MAE.
- Minimal-input configurations experienced the greatest aggregate MAE deterioration within each algorithm.

## Temporal Forecasting Robustness

![Temporal forecasting skill](results/figures/13_relative_skill_drift.png)

The results highlight why absolute forecasting error alone is insufficient when evaluating temporal model robustness.

## Research Report

Read the [full technical research report](research/report.md) for the methodology, mathematical formulations, experimental results, limitations, and conclusions.

## Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- SciPy
- Jupyter
- Conda
- Git

## Experimental Design

### Algorithms

- Persistence baseline
- Linear Regression
- Random Forest
- Histogram Gradient Boosting

### Pollutant Configurations

| Configuration | Pollutants |
|---|---|
| Full | PM2.5, NO2, SO2, CO, O3 |
| Reduced | PM2.5, NO2, CO |
| Minimal | PM2.5 |

### Dataset Splits

| Period | Observations | Purpose |
|---|---:|---|
| 2015–2018 | 6,825 | Training |
| January–June 2019 | 905 | Reference evaluation |
| January–June 2020 | 910 | Temporal evaluation |

## Repository Structure

```text
india-air-quality-ml/
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_model_training.ipynb
│   ├── 04_sensor_availability.ipynb
│   └── 05_temporal_drift.ipynb
├── research/
│   ├── report.md
│   └── software_versions.txt
├── results/
│   ├── figures/
│   └── Experimental CSV tables
├── src/
│   ├── feature_sets.json
│   └── record_environment.py
├── environment.yml
├── .gitignore
└── README.md
```

## Reproducing the Project

### 1. Obtain the dataset

Download city_day.csv from:

https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india

Place the extracted CSV in:

```text
data/raw/city_day.csv
```

Create the data/raw directory if necessary.

### 2. Configure the Python environment

Using Conda or Miniforge, run:

```bash
conda env create -f environment.yml
conda activate airquality
```

Register the Jupyter kernel if necessary:

```bash
python -m ipykernel install --user --name airquality --display-name "Python (airquality)"
```

The original software versions and dataset checksum are documented in [software_versions.txt](research/software_versions.txt).

### 3. Execute the notebooks

Open the project in VS Code or Jupyter and execute notebooks 01 through 05 in numerical order using the airquality kernel.

The processed datasets, trained models, results tables, and research figures will be generated automatically.

Raw data, processed datasets, and serialized models are excluded from version control.

## Limitations

This is an exploratory historical analysis, not a production forecasting or public health warning system.

Observed distribution changes and temporal performance deterioration do not independently establish concept drift or causality.

See the technical research report for additional limitations.

## Acknowledgments

Dataset: Rohan Rao, Air Quality Data in India (2015–2020), Kaggle.

ChatGPT was used for coding guidance and documentation support.
