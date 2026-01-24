# Modeling 

This project uses the UCI Individual Household Electric Power Consumption dataset to explore, decompose, and forecast energy usage for a single household. here 

* Stationarity testing (ADF) and ACF/PACF
* Classical and STL decomposition
* Initial forecasting with ARIMA, SARIMA, and Prophet
* Metric-based comparison (RMSE, MAE, AIC, BIC)

### ACF / PACF
Plotted up to 48 lags:
- Baseline forecasting (naive/seasonal naive, moving average)
- Used patterns in ACF/PACF to choose candidate ARIMA/SARIMA orders (e.g. small p,q and weekly seasonality with period 7)

### Time Series Decomposition
* Classical decomposition (seasonal_decompose)
Applied additive decomposition with a suitable period (e.g. 7 or 365, depending on focus):
* Components:
Trend: long‑term movements in daily energy consumption.
Seasonal: repeated yearly pattern (higher around winter/holidays).
Residual: remaining noise/unexplained variation.

### STL decomposition
* Applied STL (Seasonal–Trend decomposition using LOESS)
* STL provides:
Smoother, more robust trend
Flexible seasonal component (can handle some non‑constant seasonality)
Residuals suitable for later anomaly detection.

### Initial Forecasting
### Train–test split
Used the last 30 days as an out‑of‑sample test set:
All models are trained on train and evaluated on test

a simple AR (Autoregressive) model as base model is a great way to understand how the memory of your data works. An AR(p) model predicts the next value based on a weighted sum of the previous p values. For example, an AR(1) model says Today's power usage depends on yesterday's usage. 
Choosing the Lag p We usually look at the PACF (Partial Autocorrelation Function) plot to decide the lag. 
If the PACF cuts off after 7 lags, we might choose p=7. 
For household energy, p=7 is common because today often looks like the same day last week.

### SARIMA (seasonal ARIMA)
### Captured weekly seasonality with s=7
Extracted AIC and BIC, and compared them with ARIMA.
Plotted forecasts vs actual test series.
Again computed RMSE and MAE

### Prophet model
Extracted predictions for the last 30 days and compared to test.
Computed RMSE and MAE for Prophet.
Plotted Prophet’s forecast and components (trend, yearly seasonality).


### Evaluation and Comparison
For all three models (ARIMA, SARIMA, Prophet) you computed:
RMSE (root mean squared error)
MAE (mean absolute error)
AIC and BIC (for ARIMA/SARIMA only)


| Model   | RMSE   | MAE     | AIC      | BIC      |
| ------- | ----   | ---     | ---      | ---      |
| AR      | 0.2680 | 0.2112  | 570.843  | 618.073  |
| SARIMA  | 0.3913 | 0.3350  | 504.871  | 531.103  |
| Prophet | 0.2971 | 0.2154  | N/A      | N/A      |
