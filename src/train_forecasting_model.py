
import os
import joblib
import numpy as np
import pandas as pd

from sklearn.preprocessing import OrdinalEncoder
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

print("=" * 65)
print("SMART RETAIL DEMAND FORECASTING - MODEL TRAINING")
print("=" * 65)

# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

data_path = "data/processed/retail_forecasting_features.csv.gz"

print("\n1. Loading forecasting dataset...")

columns = [
    "date", "store_nbr", "family", "city", "state",
    "store_type", "cluster", "sales", "onpromotion",
    "month", "day", "day_of_week", "week_of_year",
    "quarter", "year", "is_weekend",
    "is_holiday", "is_national_holiday",
    "is_local_holiday", "is_regional_holiday",
    "lag_1", "lag_7", "lag_14", "lag_30",
    "rolling_mean_7", "rolling_mean_30"
]

df = pd.read_csv(
    data_path,
    compression="gzip",
    usecols=columns,
    low_memory=False,
    parse_dates=["date"]
)

print("Dataset loaded:", df.shape)

# --------------------------------------------------
# 2. CHRONOLOGICAL TRAIN-TEST SPLIT
# --------------------------------------------------

print("\n2. Splitting data by date...")

max_date = df["date"].max()
test_start = max_date - pd.Timedelta(days=90)

train_mask = df["date"] < test_start
test_mask = df["date"] >= test_start

train_df = df.loc[train_mask]
test_df = df.loc[test_mask]

print("\n--- TRAIN TEST SPLIT ---")
print("Training period:", train_df["date"].min(), "to", train_df["date"].max())
print("Testing period:", test_df["date"].min(), "to", test_df["date"].max())
print("Training rows:", len(train_df))
print("Testing rows:", len(test_df))

# --------------------------------------------------
# 3. SELECT FEATURES
# --------------------------------------------------

categorical_features = [
    "family",
    "city",
    "state",
    "store_type"
]

numeric_features = [
    "store_nbr",
    "cluster",
    "onpromotion",
    "month",
    "day",
    "day_of_week",
    "week_of_year",
    "quarter",
    "year",
    "is_weekend",
    "is_holiday",
    "is_national_holiday",
    "is_local_holiday",
    "is_regional_holiday",
    "lag_1",
    "lag_7",
    "lag_14",
    "lag_30",
    "rolling_mean_7",
    "rolling_mean_30"
]

feature_columns = categorical_features + numeric_features

# --------------------------------------------------
# 4. BASELINE MODEL
# --------------------------------------------------

print("\n3. Evaluating baseline model...")

y_test = test_df["sales"].to_numpy()
baseline_predictions = test_df["lag_7"].to_numpy()

baseline_mae = mean_absolute_error(
    y_test,
    baseline_predictions
)

baseline_rmse = np.sqrt(
    mean_squared_error(
        y_test,
        baseline_predictions
    )
)

baseline_wape = (
    np.abs(y_test - baseline_predictions).sum()
    / np.abs(y_test).sum()
) * 100

print("\n--- BASELINE RESULTS ---")
print("Baseline MAE:", round(baseline_mae, 4))
print("Baseline RMSE:", round(baseline_rmse, 4))
print("Baseline WAPE:", round(baseline_wape, 2), "%")

# --------------------------------------------------
# 5. PREPARE TRAINING DATA
# --------------------------------------------------

print("\n4. Preparing model features...")

# Use a reproducible sample to keep training manageable.
sample_size = min(300_000, len(train_df))

train_sample = train_df.sample(
    n=sample_size,
    random_state=42
)

X_train = train_sample[feature_columns].copy()
y_train = train_sample["sales"].copy()

X_test = test_df[feature_columns].copy()

# Encode categorical columns.
encoder = OrdinalEncoder(
    handle_unknown="use_encoded_value",
    unknown_value=-1
)

X_train[categorical_features] = encoder.fit_transform(
    X_train[categorical_features].fillna("Unknown").astype(str)
)

X_test[categorical_features] = encoder.transform(
    X_test[categorical_features].fillna("Unknown").astype(str)
)

# Fill any remaining missing feature values.
X_train = X_train.fillna(0)
X_test = X_test.fillna(0)

print("Training sample:", X_train.shape)
print("Testing features:", X_test.shape)

# --------------------------------------------------
# 6. TRAIN MACHINE LEARNING MODEL
# --------------------------------------------------

print("\n5. Training HistGradientBoosting model...")
print("Please wait. Training may take a few minutes.")

model = HistGradientBoostingRegressor(
    max_iter=100,
    learning_rate=0.1,
    max_leaf_nodes=31,
    l2_regularization=1.0,
    early_stopping=True,
    random_state=42
)

model.fit(X_train, y_train)

print("Model training completed!")

# --------------------------------------------------
# 7. MAKE PREDICTIONS
# --------------------------------------------------

print("\n6. Making predictions...")

predictions = model.predict(X_test)

# Sales predictions cannot be negative.
predictions = np.maximum(predictions, 0)

# --------------------------------------------------
# 8. MODEL EVALUATION
# --------------------------------------------------

print("\n7. Evaluating trained model...")

model_mae = mean_absolute_error(
    y_test,
    predictions
)

model_rmse = np.sqrt(
    mean_squared_error(
        y_test,
        predictions
    )
)

model_wape = (
    np.abs(y_test - predictions).sum()
    / np.abs(y_test).sum()
) * 100

print("\n--- MACHINE LEARNING RESULTS ---")
print("Model MAE:", round(model_mae, 4))
print("Model RMSE:", round(model_rmse, 4))
print("Model WAPE:", round(model_wape, 2), "%")

# --------------------------------------------------
# 9. COMPARE BASELINE AND ML MODEL
# --------------------------------------------------

print("\n8. Comparing models...")

metrics = pd.DataFrame({
    "Model": ["Baseline (Lag 7)", "HistGradientBoosting"],
    "MAE": [baseline_mae, model_mae],
    "RMSE": [baseline_rmse, model_rmse],
    "WAPE": [baseline_wape, model_wape]
})

print("\n--- MODEL COMPARISON ---")
print(metrics.to_string(index=False))

# --------------------------------------------------
# 10. SAVE MODEL AND RESULTS
# --------------------------------------------------

print("\n9. Saving model and results...")

os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)

joblib.dump(
    model,
    "models/retail_forecasting_model.pkl"
)

joblib.dump(
    encoder,
    "models/category_encoder.pkl"
)

predictions_df = test_df[
    ["date", "store_nbr", "family", "sales"]
].copy()

predictions_df["predicted_sales"] = predictions

predictions_df.to_csv(
    "reports/forecast_predictions.csv",
    index=False
)

metrics.to_csv(
    "reports/model_metrics.csv",
    index=False
)

print("\n--- SAVED FILES ---")
print("Model: models/retail_forecasting_model.pkl")
print("Encoder: models/category_encoder.pkl")
print("Predictions: reports/forecast_predictions.csv")
print("Metrics: reports/model_metrics.csv")

print("\n" + "=" * 65)
print("MACHINE LEARNING TRAINING COMPLETED SUCCESSFULLY!")
print("=" * 65)
