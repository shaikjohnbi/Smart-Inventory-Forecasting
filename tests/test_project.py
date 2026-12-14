

import os
import unittest
import joblib
import pandas as pd

class TestSmartRetailProject(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.forecast_path = "reports/forecast_predictions.csv"
        cls.metrics_path = "reports/model_metrics.csv"
        cls.inventory_path = "reports/inventory_recommendations.csv"

        cls.model_path = "models/retail_forecasting_model.pkl"
        cls.encoder_path = "models/category_encoder.pkl"

        cls.forecast = pd.read_csv(
            cls.forecast_path,
            parse_dates=["date"]
        )

        cls.metrics = pd.read_csv(cls.metrics_path)

        cls.inventory = pd.read_csv(cls.inventory_path)

    # ------------------------------------------
    # 1. CHECK PROJECT FILES
    # ------------------------------------------

    def test_required_files_exist(self):

        required_files = [
            self.forecast_path,
            self.metrics_path,
            self.inventory_path,
            self.model_path,
            self.encoder_path
        ]

        for file in required_files:

            with self.subTest(file=file):
                self.assertTrue(
                    os.path.exists(file),
                    f"Missing file: {file}"
                )

    # ------------------------------------------
    # 2. CHECK FORECAST DATA
    # ------------------------------------------

    def test_forecast_columns(self):

        required_columns = [
            "date",
            "store_nbr",
            "family",
            "sales",
            "predicted_sales"
        ]

        for column in required_columns:
            self.assertIn(column, self.forecast.columns)

    def test_forecast_not_empty(self):

        self.assertGreater(len(self.forecast), 0)

    def test_forecast_missing_values(self):

        columns = [
            "date",
            "store_nbr",
            "family",
            "sales",
            "predicted_sales"
        ]

        self.assertFalse(
            self.forecast[columns].isnull().any().any()
        )

    def test_predictions_non_negative(self):

        self.assertTrue(
            (self.forecast["predicted_sales"] >= 0).all()
        )

    def test_actual_sales_non_negative(self):

        self.assertTrue(
            (self.forecast["sales"] >= 0).all()
        )

    # ------------------------------------------
    # 3. CHECK MODEL METRICS
    # ------------------------------------------

    def test_metrics_columns(self):

        required_columns = [
            "Model",
            "MAE",
            "RMSE",
            "WAPE"
        ]

        for column in required_columns:
            self.assertIn(column, self.metrics.columns)

    def test_metrics_are_valid(self):

        for column in ["MAE", "RMSE", "WAPE"]:

            self.assertTrue(
                pd.api.types.is_numeric_dtype(
                    self.metrics[column]
                )
            )

            self.assertTrue(
                (self.metrics[column] >= 0).all()
            )

    # ------------------------------------------
    # 4. CHECK INVENTORY DATA
    # ------------------------------------------

    def test_inventory_columns(self):

        required_columns = [
            "store_nbr",
            "family",
            "average_daily_demand",
            "safety_stock",
            "reorder_point",
            "inventory_priority"
        ]

        for column in required_columns:
            self.assertIn(column, self.inventory.columns)

    def test_inventory_not_empty(self):

        self.assertGreater(len(self.inventory), 0)

    def test_inventory_unique_combinations(self):

        self.assertFalse(
            self.inventory.duplicated(
                subset=["store_nbr", "family"]
            ).any()
        )

    def test_inventory_values_non_negative(self):

        columns = [
            "average_daily_demand",
            "demand_std",
            "safety_stock",
            "reorder_point",
            "review_period_demand"
        ]

        for column in columns:

            self.assertTrue(
                (self.inventory[column] >= 0).all(),
                f"Negative values found in {column}"
            )

    def test_inventory_priorities(self):

        valid_priorities = {
            "High",
            "Medium",
            "Normal"
        }

        actual_priorities = set(
            self.inventory["inventory_priority"].unique()
        )

        self.assertTrue(
            actual_priorities.issubset(valid_priorities)
        )

    # ------------------------------------------
    # 5. CHECK SAVED MODEL
    # ------------------------------------------

    def test_saved_model_loads(self):

        model = joblib.load(self.model_path)

        self.assertTrue(
            hasattr(model, "predict")
        )

    def test_saved_encoder_loads(self):

        encoder = joblib.load(self.encoder_path)

        self.assertTrue(
            hasattr(encoder, "transform")
        )


if __name__ == "__main__":

    print("\n" + "=" * 60)
    print("SMART RETAIL PROJECT - AUTOMATED TESTING")
    print("=" * 60)

    unittest.main(verbosity=2)
