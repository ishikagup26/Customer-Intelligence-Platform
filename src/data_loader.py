from pathlib import Path

import pandas as pd


class OlistDataLoader:
    """
    Loads all Olist datasets.
    """

    def __init__(self):

        self.project_root = Path(__file__).resolve().parents[1]

        self.data_path = (
            self.project_root
            / "data"
            / "raw"
            / "olist"
        )

    def load(self):

        datasets = {

            "customers":
                pd.read_csv(
                    self.data_path /
                    "olist_customers_dataset.csv"
                ),

            "orders":
                pd.read_csv(
                    self.data_path /
                    "olist_orders_dataset.csv"
                ),

            "order_items":
                pd.read_csv(
                    self.data_path /
                    "olist_order_items_dataset.csv"
                ),

            "payments":
                pd.read_csv(
                    self.data_path /
                    "olist_order_payments_dataset.csv"
                ),

            "reviews":
                pd.read_csv(
                    self.data_path /
                    "olist_order_reviews_dataset.csv"
                ),

            "products":
                pd.read_csv(
                    self.data_path /
                    "olist_products_dataset.csv"
                ),

            "sellers":
                pd.read_csv(
                    self.data_path /
                    "olist_sellers_dataset.csv"
                ),

            "geolocation":
                pd.read_csv(
                    self.data_path /
                    "olist_geolocation_dataset.csv"
                ),

            "category_translation":
                pd.read_csv(
                    self.data_path /
                    "product_category_name_translation.csv"
                )

        }

        return datasets