# Portfolio Optimization Using Time Series Forecasting

## Overview

This project implements a financial time series forecasting pipeline for portfolio optimization using historical market data from Yahoo Finance. The objective is to analyze financial assets, develop forecasting models, and apply the forecasting results to optimize an investment portfolio.

The project evaluates both classical statistical methods (ARIMA) and deep learning techniques (LSTM) to forecast Tesla (TSLA) stock prices. The resulting forecasts will be used in later stages to construct and evaluate an optimized investment portfolio.

---

## Features

- Historical financial data analysis
- Exploratory Data Analysis (EDA)
- Data preprocessing and feature engineering
- Stationarity testing
- Financial risk analysis
- ARIMA forecasting
- LSTM forecasting
- LSTM hyperparameter optimization

---

## Assets

The analysis includes the following assets:

| Ticker | Asset |
|---------|-------|
| TSLA | Tesla Inc. |
| SPY | SPDR S&P 500 ETF |
| BND | Vanguard Total Bond Market ETF |

Historical data covers the period **January 2015 – June 2026**.

---

## Project Structure

```text
portfolio-optimization/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 1_data_exploration.ipynb
│   └── time_series_forcasting.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── build_model.py
│   ├── train_lstm.py
│   └── evaluate_lstm.py
│
├── scripts/
├── tests/
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/bemnetne/portfolio-optimization.git
cd portfolio-optimization
```

Create and activate a virtual environment.

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

---

## Running the Project

The project is organized into Jupyter notebooks, with each notebook representing a major stage of the workflow.

### 1. Data Exploration

Run:

```text
notebooks/1_data_exploration.ipynb
```

This notebook performs:

- Historical data loading
- Data quality assessment
- Exploratory Data Analysis (EDA)
- Feature engineering
- Stationarity analysis
- Financial risk analysis
- Processed dataset generation for forecasting

---

### 2. Time Series Forecasting

Run:

```text
notebooks/time_series_forcasting.ipynb
```

This notebook performs:

- Data preparation for forecasting
- ARIMA model development and evaluation
- LSTM model development and evaluation
- Hyperparameter optimization
- Model comparison
- Selection of the best-performing forecasting model

---

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Statsmodels
- pmdarima
- TensorFlow / Keras
- YFinance

---

## Current Status

### Completed

- Data preprocessing
- Exploratory Data Analysis
- Stationarity testing
- Risk analysis
- ARIMA forecasting
- LSTM forecasting
- LSTM hyperparameter optimization

### Planned

- Future stock price forecasting
- Portfolio optimization using Modern Portfolio Theory (MPT)
- Efficient Frontier generation
- Portfolio backtesting
- Strategy performance evaluation

---

## License

This project was developed as part of the **10 Academy Data Engineering & Machine Learning Program**.