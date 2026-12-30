"""Create and save sales charts using Matplotlib."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


def _save(fig: plt.Figure, output_path: Path) -> None:
    fig.tight_layout()
    fig.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def generate_charts(analysis: dict, output_dir: Path) -> list[str]:
    """Write charts supported by the available columns and return their names."""
    output_dir.mkdir(parents=True, exist_ok=True)
    charts = []
    monthly = analysis["monthly"]

    if not monthly.empty:
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(monthly["month"], monthly["revenue"], marker="o", color="#2563eb")
        ax.set(title="Monthly Sales Trend", xlabel="Month", ylabel="Revenue")
        ax.tick_params(axis="x", rotation=45)
        ax.grid(axis="y", alpha=0.25)
        _save(fig, output_dir / "monthly_sales_trend.png")
        charts.append("monthly_sales_trend.png")

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.bar(monthly["month"], monthly["revenue"], color="#0f766e")
        ax.set(title="Monthly Revenue Comparison", xlabel="Month", ylabel="Revenue")
        ax.tick_params(axis="x", rotation=45)
        ax.grid(axis="y", alpha=0.25)
        _save(fig, output_dir / "monthly_revenue_comparison.png")
        charts.append("monthly_revenue_comparison.png")

    products = analysis["products_by_quantity"].head(10)
    if not products.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(products["product"].astype(str)[::-1], products["quantity"][::-1], color="#7c3aed")
        ax.set(title="Top 10 Best-Selling Products", xlabel="Units Sold", ylabel="Product")
        ax.grid(axis="x", alpha=0.25)
        _save(fig, output_dir / "top_10_products.png")
        charts.append("top_10_products.png")

    cities = analysis["cities_by_revenue"].head(10)
    if not cities.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(cities["city"].astype(str)[::-1], cities["revenue"][::-1], color="#ea580c")
        ax.set(title="City-wise Sales (Top 10)", xlabel="Revenue", ylabel="City")
        ax.grid(axis="x", alpha=0.25)
        _save(fig, output_dir / "city_wise_sales.png")
        charts.append("city_wise_sales.png")

    categories = analysis["categories_by_revenue"].head(8)
    if not categories.empty:
        fig, ax = plt.subplots(figsize=(8, 7))
        ax.pie(
            categories["revenue"],
            labels=categories["category"],
            autopct="%1.1f%%",
            startangle=90,
        )
        ax.set_title("Revenue by Category")
        _save(fig, output_dir / "category_wise_sales.png")
        charts.append("category_wise_sales.png")

    if not monthly.empty:
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.bar(monthly["month"], monthly["revenue"], color="#0891b2", label="Revenue")
        ax.set(title="Sales Performance by Month", xlabel="Month", ylabel="Revenue")
        ax.tick_params(axis="x", rotation=45)
        if monthly["orders"].notna().any():
            order_axis = ax.twinx()
            order_axis.plot(
                monthly["month"],
                monthly["orders"],
                color="#be123c",
                marker="o",
                label="Orders",
            )
            order_axis.set_ylabel("Orders")
            handles, labels = ax.get_legend_handles_labels()
            order_handles, order_labels = order_axis.get_legend_handles_labels()
            ax.legend(handles + order_handles, labels + order_labels, loc="upper left")
        ax.grid(axis="y", alpha=0.25)
        _save(fig, output_dir / "sales_performance.png")
        charts.append("sales_performance.png")
    elif not analysis["products_by_revenue"].empty:
        products_by_revenue = analysis["products_by_revenue"].head(10)
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(
            products_by_revenue["product"].astype(str)[::-1],
            products_by_revenue["revenue"][::-1],
            color="#0891b2",
        )
        ax.set(title="Sales Performance by Product", xlabel="Revenue", ylabel="Product")
        ax.grid(axis="x", alpha=0.25)
        _save(fig, output_dir / "sales_performance.png")
        charts.append("sales_performance.png")

    return charts
