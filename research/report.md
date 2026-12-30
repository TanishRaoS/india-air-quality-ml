
# Next-Day Air Quality Forecasting Under Limited Pollutant Availability and Temporal Distribution Shift

### A Machine Learning Study of Five Indian Cities

## Abstract

Reliable air quality forecasting can support environmental monitoring and public health awareness. However, incomplete pollutant measurements and changing environmental conditions may limit the effectiveness of machine learning models.

This study investigates next-day Air Quality Index (AQI) forecasting under restricted pollutant availability and temporal distribution shift. Using historical air quality data from five Indian cities, three machine learning algorithms were evaluated across three pollutant input configurations, producing nine trained configurations.

Models were trained on 6,825 observations from 2015–2018 and evaluated on 905 observations from January–June 2019 and 910 observations from January–June 2020.

In 2019, all nine configurations outperformed a persistence baseline. Histogram Gradient Boosting achieved a mean absolute error (MAE) of 22.393, representing a 13.26% improvement over persistence. Reducing its pollutant inputs from five to three increased MAE by only 3.41%.

However, all nine configurations underperformed persistence in 2020, when median AQI decreased by approximately 31.50%. Minimal-input configurations exhibited the greatest aggregate MAE deterioration within each algorithm.

These findings demonstrate the importance of evaluating forecasting systems under both restricted measurement availability and changing environmental distributions.

## 1. Introduction

Air pollution represents an important environmental and public health concern. Machine learning provides a computational approach to forecasting future pollution conditions using historical measurements.

Nevertheless, the availability of pollutant measurements varies geographically, and models trained on historical data may encounter environmental conditions that differ substantially from their training distributions.

Rather than focusing exclusively on maximizing forecasting accuracy, this project investigates the relationship between pollutant availability, predictive performance, severe pollution detection, and temporal robustness.

## 2. Research Questions

1. How does reducing pollutant availability affect next-day AQI forecasting performance?
2. Can reduced-input models outperform a conventional persistence baseline?
3. Does minimizing overall forecasting error improve severe pollution detection?
4. How does predictive performance change between 2019 and 2020 without model retraining?
5. Do these relationships vary geographically?

## 3. Dataset and Exploratory Analysis

The study uses the city_day.csv file from Rohan Rao's Air Quality Data in India (2015–2020) dataset, distributed through Kaggle.

The original dataset contains 29,531 daily city-level records across 26 Indian cities, spanning January 1, 2015, to July 1, 2020.

No duplicate rows or duplicate city-date pairs were identified. Approximately 15.85% of reported AQI values were missing.

Five cities were selected by requiring at least 250 valid AQI observations in each training year from 2015 through 2018:

- Bengaluru
- Chennai
- Delhi
- Hyderabad
- Lucknow

These cities contained 7,302 records during the training period before preprocessing.

PM10 measurements were entirely unavailable in Chennai and Lucknow during the training period. Consequently, PM10 was excluded from the primary experimental configurations.

![Pollutant availability](../results/figures/02_city_missingness.png)

Delhi and Lucknow exhibited higher historical pollution levels and greater seasonal variability than the other selected cities.

![Historical AQI trends](../results/figures/03_monthly_aqi_trends.png)

## 4. Methodology

### 4.1 Data Preprocessing

Invalid negative measurements were converted to missing values. Observations without valid next-day AQI targets were excluded.

Previous-day pollutant features were constructed using exact calendar-date matching within each city.

Missing predictor values were handled through median imputation fitted exclusively on training data. City identities were transformed using one-hot encoding.

### 4.2 Forecasting Target

For each city, the objective was to predict AQI on day t+1 using pollutant measurements available by the end of day t, previous-day measurements, city identity, and seasonal information.

Pollutant measurements from the target day were excluded to prevent future information leakage.

Current-day AQI was excluded from all sensor-based machine learning configurations and reserved for the separate persistence baseline.

### 4.3 Seasonal Feature Engineering

Calendar months were encoded cyclically:

$$
x_{\sin} = \sin\left(\frac{2\pi(m-1)}{12}\right)
$$

$$
x_{\cos} = \cos\left(\frac{2\pi(m-1)}{12}\right)
$$

where m represents the forecast target month.

This encoding preserves the cyclical relationship between December and January.

### 4.4 Pollutant Input Configurations

| Configuration | Pollutants | Input columns before encoding |
|---|---|---:|
| Full | PM2.5, NO2, SO2, CO, O3 | 13 |
| Reduced | PM2.5, NO2, CO | 9 |
| Minimal | PM2.5 | 5 |

Each configuration includes current-day and previous-day measurements for its selected pollutants, as well as city identity and two seasonal features.

These configurations represent permanently restricted pollutant availability rather than unexpected sensor failures during deployment.

### 4.5 Forecasting Algorithms

**Persistence baseline:** Predicts tomorrow's AQI using today's observed AQI.

**Linear Regression:** Estimates a linear relationship between input features and the prediction target by minimizing squared residuals.

**Random Forest:** Combines predictions from 200 decision trees to capture nonlinear relationships.

**Histogram Gradient Boosting:** Sequentially constructs trees to improve predictions, using 200 boosting iterations with early stopping disabled.

Fixed hyperparameters and a random seed of 42 were used where applicable. No hyperparameter optimization was performed on the evaluation periods.

### 4.6 Chronological Dataset Splitting

| Period | Purpose | Observations |
|---|---|---:|
| 2015–2018 | Training | 6,825 |
| January–June 2019 | Reference evaluation | 905 |
| January–June 2020 | Temporal evaluation | 910 |
| Total | | 8,640 |

Splitting was performed by target date to maintain chronological separation.

The 2020 evaluation was conducted without retraining or modifying the models after their original training.

### 4.7 Evaluation Metrics

Mean Absolute Error:

$$
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat{y}_i|
$$

Root Mean Squared Error:

$$
RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2}
$$

Coefficient of Determination:

$$
R^2=1-\frac{\sum_i(y_i-\hat{y}_i)^2}{\sum_i(y_i-\bar{y})^2}
$$

Forecasting improvement relative to persistence:

$$
Skill=100\left(1-\frac{MAE_{model}}{MAE_{persistence}}\right)
$$

Positive skill indicates improvement over persistence, while negative skill indicates inferior performance.

Severe-event recall and precision were also calculated using AQI greater than 400 as the operational threshold.

The two-sample Kolmogorov–Smirnov statistic was used descriptively to characterize distribution differences between evaluation periods.

## 5. Results

### 5.1 Initial Forecasting Performance

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Histogram Gradient Boosting | 22.393 | 33.124 | 0.851 |
| Random Forest | 22.616 | 33.869 | 0.845 |
| Linear Regression | 23.045 | 32.441 | 0.858 |
| Persistence | 25.814 | 40.272 | 0.780 |

All three full-input machine learning models outperformed persistence in 2019.

Histogram Gradient Boosting achieved the lowest MAE, while Linear Regression achieved the lowest RMSE and highest R².

![Model comparison](../results/figures/04_model_comparison.png)

![Delhi forecasts](../results/figures/06_delhi_forecasts.png)

### 5.2 Impact of Limited Pollutant Availability

| Model | Five pollutants | Three pollutants | One pollutant |
|---|---:|---:|---:|
| Linear Regression | 23.045 | 24.331 | 24.892 |
| Random Forest | 22.616 | 23.270 | 25.177 |
| Histogram Gradient Boosting | 22.393 | 23.157 | 24.574 |

Reducing pollutant inputs from five to three increased Histogram Gradient Boosting MAE by 3.41%.

Reducing inputs from five pollutants to one increased its MAE by 9.74%. Nevertheless, the minimal configuration still outperformed persistence by approximately 4.81% in 2019.

All nine configurations outperformed persistence in aggregate 2019 MAE.

![Limited pollutant availability](../results/figures/07_sensor_availability.png)

### 5.3 Severe Pollution Detection

The 2019 evaluation period contained 17 observations with AQI greater than 400.

Full Random Forest detected 15 of these observations, achieving the highest recall of 88.24%.

Linear Regression detected 14 of 17 severe observations across each pollutant configuration.

Despite achieving the lowest overall MAE, full Histogram Gradient Boosting detected only 11 of the 17 severe observations.

This illustrates that minimizing aggregate forecasting error does not necessarily maximize severe pollution detection.

![Severe event detection](../results/figures/08_severe_event_detection.png)

### 5.4 Geographic Variation

Forecasting improvements varied substantially across cities.

All nine configurations outperformed persistence in Lucknow. Full Histogram Gradient Boosting reduced Lucknow's MAE by approximately 31.8%.

However, none of the nine configurations outperformed persistence in Bengaluru or Hyderabad during the 2019 evaluation period.

![City performance](../results/figures/09_city_performance.png)

### 5.5 Temporal Distribution Shift

Substantial changes in pollutant and AQI distributions were observed between 2019 and 2020.

| Variable | 2019 median | 2020 median | Change |
|---|---:|---:|---:|
| PM2.5 | 56.80 | 38.88 | -31.55% |
| NO2 | 32.43 | 21.23 | -34.54% |
| SO2 | 7.35 | 7.11 | -3.27% |
| CO | 0.99 | 0.86 | -13.13% |
| O3 | 39.25 | 33.91 | -13.61% |
| AQI | 127 | 87 | -31.50% |

The AQI distribution exhibited a Kolmogorov–Smirnov statistic of 0.358.

![Distribution shift](../results/figures/10_distribution_shift.png)

### 5.6 Temporal Forecasting Performance

| Model | Configuration | 2019 MAE | 2020 MAE |
|---|---|---:|---:|
| Linear Regression | Full | 23.045 | 27.598 |
| Linear Regression | Reduced | 24.331 | 28.752 |
| Linear Regression | Minimal | 24.892 | 33.731 |
| Random Forest | Full | 22.616 | 21.205 |
| Random Forest | Reduced | 23.270 | 22.039 |
| Random Forest | Minimal | 25.177 | 27.859 |
| Histogram Gradient Boosting | Full | 22.393 | 20.834 |
| Histogram Gradient Boosting | Reduced | 23.157 | 21.484 |
| Histogram Gradient Boosting | Minimal | 24.574 | 26.771 |
| Persistence | Baseline | 25.814 | 18.252 |

All nine machine learning configurations outperformed persistence in 2019 but underperformed persistence in 2020 according to aggregate MAE.

Although full Histogram Gradient Boosting's absolute MAE decreased in 2020, its relative forecasting skill deteriorated from +13.26% to -14.15%.

Therefore, decreasing absolute forecasting error did not necessarily indicate improved relative forecasting performance.

![Relative forecasting skill](../results/figures/13_relative_skill_drift.png)

Minimal-input configurations experienced the greatest aggregate MAE deterioration within each algorithm, suggesting that broader pollutant availability may provide greater robustness under the observed distribution changes.

### 5.7 Prediction Bias

Mean prediction bias was calculated as predicted AQI minus observed AQI, averaged across observations.

All nine machine learning configurations exhibited increased positive bias in 2020.

Full Histogram Gradient Boosting's mean bias increased from +2.825 to +13.336 AQI points.

Minimal Linear Regression's mean bias increased from +8.675 to +28.111 AQI points.

In contrast, persistence remained nearly unbiased on average, with mean biases of +0.681 and +0.718 in 2019 and 2020, respectively.

Increased overprediction is consistent with the observed deterioration in relative forecasting skill.

## 6. Discussion

The results demonstrate a trade-off between restricted pollutant availability and predictive performance.

Reduced-input configurations retained much of the forecasting performance of full-input configurations during the 2019 evaluation period. This suggests that useful forecasting models may be possible even when certain pollutant measurements are unavailable.

However, the temporal evaluation revealed important limitations. Models that outperformed persistence in 2019 failed to do so in 2020 despite using identical trained parameters.

Changes in pollutant and AQI distributions, accompanied by increased prediction bias, highlight the importance of evaluating forecasting models against contemporary baselines.

The results also demonstrate that aggregate forecasting error, severe-event detection, geographic variation, and temporal robustness capture different aspects of model performance.

## 7. Limitations

- The study is restricted to five selected Indian cities and two evaluation periods.
- The dataset excludes meteorological variables such as wind, temperature, and humidity from the model inputs.
- Missing measurements do not necessarily represent sensor failures.
- Reduced-input experiments simulate restricted pollutant availability, not unexpected outages or measurement noise.
- Reducing pollutant types does not directly establish financial savings.
- Reported AQI may depend on the pollutants available for its calculation.
- Excluding missing targets may introduce selection bias.
- Only 17 severe observations occurred in the 2019 evaluation period and four in 2020, limiting conclusions about severe-event detection.
- The persistence baseline requires current-day AQI, which may not be available under restricted monitoring.
- Temporal performance changes do not independently establish concept drift or causal relationships.
- The evaluation does not establish the causal effects of COVID-19 lockdowns.
- No formal uncertainty intervals or statistical significance tests were used to compare model performance.

## 8. Future Work

Potential extensions include incorporating meteorological data, evaluating unseen cities, investigating unexpected sensor outages, quantifying uncertainty through time-aware resampling, and developing adaptive forecasting models that respond to changing data distributions.

Future adaptation experiments should use separate evaluation data to avoid tuning against the existing 2020 test period.

## 9. Conclusion

This study evaluated nine machine learning configurations for next-day AQI forecasting under limited pollutant availability and temporal distribution shift.

The results indicate that reduced pollutant availability can preserve useful predictive performance under certain conditions. Nevertheless, performance advantages observed in one evaluation period may disappear under changing environmental distributions.

The findings emphasize the importance of temporal evaluation, appropriate baselines, city-level analysis, and severe-event detection when assessing environmental forecasting systems.

## 10. Reproducibility

The complete computational workflow is organized into five sequential Jupyter notebooks covering exploratory analysis, preprocessing, model training, pollutant availability experiments, and temporal evaluation.

Experimental tables, research figures, feature configurations, software versions, and a dataset checksum are included in the repository.

The temporal evaluation reproduced the original 2019 MAE results using previously saved models.

All five notebooks were additionally executed in a clean temporary project directory using the recorded software environment. All nine numerical results tables were reproduced, and all nine trained models and thirteen research figures were regenerated.

## 11. Data Source and Acknowledgments

Rao, R. Air Quality Data in India (2015–2020). Kaggle.

https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india

This is a personal exploratory machine learning project and has not undergone peer review.

ChatGPT was used for programming guidance, code generation, experimental design assistance, interpretation, and documentation support. The project author executed the notebooks locally, reviewed the results, and maintained the repository.
