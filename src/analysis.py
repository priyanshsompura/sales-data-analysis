"""Calculate sales metrics and ranked breakdowns from cleaned data."""

import numpy as np
import pandas as pd


def _rank_by(frame: pd.DataFrame, dimension: str, measure: str) -> pd.DataFrame:
    if dimension not in frame.columns or measure not in frame.columns:
        return pd.DataFrame(columns=[dimension, measure])
    return (
        frame.dropna(subset=[dimension, measure])
        .groupby(dimension, as_index=False)[measure]
        .sum()
        .sort_values(measure, ascending=False)
        .reset_index(drop=True)
    )


def analyze_sales(data: pd.DataFrame) -> dict:
    """Calculate summary metrics, monthly results, and ranked dimensions."""
    total_revenue = float(data["revenue"].sum())
    if "order_id" in data.columns and data["order_id"].notna().any():
        total_orders = int(data["order_id"].nunique())
        order_count_basis = "distinct order IDs"
    else:
        total_orders = int(len(data))
        order_count_basis = "valid sales rows (no order ID column)"

    total_products_sold = (
        float(data["quantity"].sum()) if "quantity" in data.columns else None
    )
    metrics = {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "order_count_basis": order_count_basis,
        "total_products_sold": total_products_sold,
        "average_revenue_per_order": (
            total_revenue / total_orders if total_orders else None
        ),
        "valid_sales_rows": int(len(data)),
    }

    monthly = pd.DataFrame(
        columns=[
            "month",
            "revenue",
            "orders",
            "quantity",
            "date_coverage_percent",
            "growth_percent",
        ]
    )
    if "order_date" in data.columns:
        working = data.assign(month=data["order_date"].dt.to_period("M").astype(str))
        aggregations = {
            "revenue": ("revenue", "sum"),
            "first_sale_date": ("order_date", "min"),
            "last_sale_date": ("order_date", "max"),
        }
        if "order_id" in working.columns:
            aggregations["orders"] = ("order_id", "nunique")
        if "quantity" in working.columns:
            aggregations["quantity"] = ("quantity", "sum")
        monthly = (
            working.groupby("month", as_index=False)
            .agg(**aggregations)
            .sort_values("month")
            .reset_index(drop=True)
        )
        if "orders" not in monthly.columns:
            monthly["orders"] = np.nan
        if "quantity" not in monthly.columns:
            monthly["quantity"] = np.nan
        calendar_days = pd.PeriodIndex(monthly["month"], freq="M").days_in_month
        observed_days = (
            monthly["last_sale_date"] - monthly["first_sale_date"]
        ).dt.days + 1
        monthly["date_coverage_percent"] = observed_days / calendar_days * 100
        monthly = monthly.drop(columns=["first_sale_date", "last_sale_date"])
        previous = monthly["revenue"].shift(1).to_numpy(dtype=float)
        current = monthly["revenue"].to_numpy(dtype=float)
        coverage = monthly["date_coverage_percent"].to_numpy(dtype=float) >= 50
        comparable = np.zeros(len(monthly), dtype=bool)
        if len(monthly) > 1:
            comparable[1:] = coverage[1:] & coverage[:-1] & (previous[1:] != 0)
        growth = np.full(len(monthly), np.nan, dtype=float)
        growth[comparable] = (
            (current[comparable] - previous[comparable]) / previous[comparable] * 100
        )
        monthly["growth_percent"] = growth

    product_by_quantity = _rank_by(data, "product", "quantity")
    product_by_revenue = _rank_by(data, "product", "revenue")
    city_by_revenue = _rank_by(data, "city", "revenue")
    category_by_revenue = _rank_by(data, "category", "revenue")

    return {
        "metrics": metrics,
        "monthly": monthly,
        "products_by_quantity": product_by_quantity,
        "products_by_revenue": product_by_revenue,
        "cities_by_revenue": city_by_revenue,
        "categories_by_revenue": category_by_revenue,
    }
