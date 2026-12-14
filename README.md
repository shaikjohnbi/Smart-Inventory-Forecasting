
# Smart Retail Demand Forecasting & Inventory Intelligence
## Dashboard Preview

![Smart Retail Demand Forecasting Dashboard](assets/dashboard.png)

An end-to-end retail analytics and machine learning project that analyzes historical store sales, predicts demand, and generates inventory replenishment recommendations.

## Project Overview

This project uses the Store Sales - Time Series Forecasting dataset to analyze retail sales across stores and product families. It combines data engineering, exploratory data analysis, SQL analytics, machine learning, and an interactive Streamlit dashboard.

## Key Features

- Data loading, cleaning, validation, and integration
- Exploratory Data Analysis (EDA) with visualizations
- SQL-based retail business analysis
- Time-based and lag-based feature engineering
- Machine learning demand forecasting
- Model evaluation and comparison
- Inventory intelligence and reorder point recommendations
- Interactive Streamlit dashboard
- Automated project tests

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- SQL and SQLite
- SQLAlchemy
- Streamlit and Plotly
- Joblib
- Unittest

## Machine Learning Results

The model was evaluated on a chronological 90-day holdout period.

| Metric | Baseline (Lag 7) | HistGradientBoosting |
|---|---:|---:|
| MAE | 87.57 | 64.96 |
| RMSE | 335.42 | 237.50 |
| WAPE | 18.25% | 13.53% |

The machine learning model reduced MAE by approximately 25.8% compared with the baseline.

**Evaluation note:** This is a rolling one-day-ahead evaluation. Actual sales from previous test-period days are used to calculate lag features for subsequent days. It is not a fixed 90-day-ahead forecast.

## Inventory Intelligence

The project generates store- and product-family-level inventory recommendations using predicted sales as a demand proxy.

Initial assumptions:

- Lead time: 7 days
- Review period: 7 days
- Service-level Z value: 1.645 (approximately 95%)
- Priority levels are based on demand variability.

**Important limitation:** The dataset does not contain actual warehouse stock quantities or supplier lead times. Therefore, reorder points and safety stock are analytical estimates, not confirmed stockout alerts or operational purchasing instructions.

## Project Structure

```text
Smart_Inventory_Forecasting/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── data_loader.py
│   ├── load_supporting_data.py
│   ├── eda_analysis.py
│   ├── sql_loader.py
│   ├── sql_analysis.py
│   ├── prepare_forecasting_data.py
│   ├── train_forecasting_model.py
│   ├── forecast_analysis.py
│   └── inventory_intelligence.py
│
├── models/
├── dashboard/
│   └── app.py
│
├── tests/
│   └── test_project.py
│
├── reports/
│   └── figures/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset

Source: Kaggle - Store Sales - Time Series Forecasting.

The dataset contains historical retail sales, store information, oil prices, holidays, and transactions from Ecuador.

The original dataset includes records through August 15, 2017. The final year is therefore partial.

Download the dataset from Kaggle and place the extracted files in the expected `data/raw/` directory before running the pipeline.

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Smart_Inventory_Forecasting
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Prepare the dataset

Download and extract the Kaggle dataset into the expected raw data directory.

### 6. Run the data pipeline

Run these scripts from the project root, in order:

```bash
python src/data_loader.py
python src/load_supporting_data.py
python src/eda_analysis.py
python src/sql_loader.py
python src/sql_analysis.py
python src/prepare_forecasting_data.py
python src/train_forecasting_model.py
python src/forecast_analysis.py
python src/inventory_intelligence.py
```

### 7. Launch the dashboard

```bash
streamlit run dashboard/app.py
```

### 8. Run automated tests

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## Testing

The project test suite contains 15 automated tests covering generated outputs, data validity, inventory recommendations, model files, and metrics.

## Future Improvements

- Multi-step forecasting
- Forecasting at different store and product levels
- More advanced time-series models
- Integration of actual inventory and supplier lead-time data
- Automated model retraining
- Cloud deployment and monitoring

## Author

B.Tech - Computer Science and Engineering (Data Science)
