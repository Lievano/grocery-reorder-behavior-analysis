"""Reusable analysis utilities for grocery reorder behavior analytics."""

from __future__ import annotations

from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd


DATA_FILES = {
    "orders": "instacart_orders.csv",
    "order_products": "order_products.csv",
    "products": "products.csv",
    "aisles": "aisles.csv",
    "departments": "departments.csv",
}


def load_tables(data_dir: str | Path = "data") -> Dict[str, pd.DataFrame]:
    """Load all project CSV files using the expected semicolon delimiter."""
    data_dir = Path(data_dir)
    tables: Dict[str, pd.DataFrame] = {}
    for name, filename in DATA_FILES.items():
        path = data_dir / filename
        if not path.exists():
            raise FileNotFoundError(f"Missing required file: {path}")
        tables[name] = pd.read_csv(path, sep=";")
    return tables


def clean_orders(orders: pd.DataFrame) -> pd.DataFrame:
    """Normalize order-level fields and preserve first-order missing prior-day values."""
    df = orders.copy()
    int_cols = ["order_id", "user_id", "order_number", "order_dow", "order_hour_of_day"]
    for col in int_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
    df["days_since_prior_order"] = pd.to_numeric(df["days_since_prior_order"], errors="coerce")
    return df.drop_duplicates().reset_index(drop=True)


def clean_order_products(order_products: pd.DataFrame) -> pd.DataFrame:
    """Normalize order-product lines and keep missing add-to-cart sequence as nullable."""
    df = order_products.copy()
    for col in ["order_id", "product_id", "reordered"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
    df["add_to_cart_order"] = pd.to_numeric(df["add_to_cart_order"], errors="coerce").astype("Int64")
    return df.drop_duplicates().reset_index(drop=True)


def build_order_product_detail(
    orders: pd.DataFrame,
    order_products: pd.DataFrame,
    products: pd.DataFrame,
    aisles: pd.DataFrame,
    departments: pd.DataFrame,
) -> pd.DataFrame:
    """Create an enriched order-product table with product, aisle, department, and order context."""
    detail = order_products.merge(products, on="product_id", how="left")
    detail = detail.merge(aisles, on="aisle_id", how="left")
    detail = detail.merge(departments, on="department_id", how="left")
    detail = detail.merge(orders, on="order_id", how="left")
    return detail


def reorder_summary(detail: pd.DataFrame, group_col: str, min_orders: int = 20) -> pd.DataFrame:
    """Aggregate reorder volume and reorder rate by product, aisle, or department."""
    out = (
        detail.groupby(group_col, dropna=False)
        .agg(
            order_lines=("order_id", "count"),
            reordered_lines=("reordered", "sum"),
            unique_orders=("order_id", "nunique"),
            unique_users=("user_id", "nunique"),
        )
        .reset_index()
    )
    out["reorder_rate"] = out["reordered_lines"] / out["order_lines"]
    out = out[out["order_lines"] >= min_orders]
    return out.sort_values(["reorder_rate", "order_lines"], ascending=False)


def basket_size_by_order(order_products: pd.DataFrame) -> pd.DataFrame:
    """Return number of items per order."""
    return (
        order_products.groupby("order_id")
        .size()
        .rename("basket_size")
        .reset_index()
        .sort_values("basket_size", ascending=False)
    )


def order_time_profile(orders: pd.DataFrame) -> pd.DataFrame:
    """Aggregate order counts by day of week and hour of day."""
    return (
        orders.groupby(["order_dow", "order_hour_of_day"])
        .size()
        .rename("orders")
        .reset_index()
        .sort_values(["order_dow", "order_hour_of_day"])
    )


def top_products(detail: pd.DataFrame, n: int = 20) -> pd.DataFrame:
    """Return most frequently purchased products."""
    return (
        detail.groupby("product_name")
        .agg(order_lines=("order_id", "count"), reorder_rate=("reordered", "mean"))
        .reset_index()
        .sort_values("order_lines", ascending=False)
        .head(n)
    )
