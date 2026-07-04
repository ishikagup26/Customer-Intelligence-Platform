import pandas as pd


class FeatureBuilder:

    def __init__(self, datasets):

        self.customers = datasets["customers"]

        self.orders = datasets["orders"]

        self.order_items = datasets["order_items"]

        self.payments = datasets["payments"]

        self.reviews = datasets["reviews"]

        self.products = datasets["products"]

    def convert_dates(self):

        cols = [

            "order_purchase_timestamp",

            "order_approved_at",

            "order_delivered_carrier_date",

            "order_delivered_customer_date",

            "order_estimated_delivery_date"

        ]

        for col in cols:

            self.orders[col] = pd.to_datetime(
                self.orders[col]
            )

        return self

    def payment_features(self):

        return (

            self.payments

            .groupby("order_id")

            .agg(

                total_payment=(
                    "payment_value",
                    "sum"
                ),

                avg_installments=(
                    "payment_installments",
                    "mean"
                )

            )

            .reset_index()

        )

    def review_features(self):

        return (

            self.reviews

            .groupby("order_id")

            .agg(

                avg_review=(
                    "review_score",
                    "mean"
                )

            )

            .reset_index()

        )

    def basket_features(self):

        return (

            self.order_items

            .groupby("order_id")

            .agg(

                basket_size=(
                    "order_item_id",
                    "count"
                ),

                total_price=(
                    "price",
                    "sum"
                ),

                freight_cost=(
                    "freight_value",
                    "sum"
                )

            )

            .reset_index()

        )

    def build_customer_master(self):
        """
        Build the customer-level master dataset.
        """

        self.convert_dates()

        payment_df = self.payment_features()
        review_df = self.review_features()
        basket_df = self.basket_features()

        master = (
            self.customers
            .merge(
                self.orders,
                on="customer_id",
                how="inner"
            )
            .merge(
                payment_df,
                on="order_id",
                how="left"
            )
            .merge(
                review_df,
                on="order_id",
                how="left"
            )
            .merge(
                basket_df,
                on="order_id",
                how="left"
            )
        )

        return (
            master
            .groupby("customer_unique_id")
            .agg(
                customer_state=("customer_state", "first"),
                customer_city=("customer_city", "first"),
                total_orders=("order_id", "nunique"),
                total_payment=("total_payment", "sum"),
                average_order_value=("total_payment", "mean"),
                average_review_score=("avg_review", "mean"),
                average_basket_size=("basket_size", "mean"),
                average_freight_cost=("freight_cost", "mean"),
                first_purchase=("order_purchase_timestamp", "min"),
                last_purchase=("order_purchase_timestamp", "max")
            )
            .reset_index()
        )