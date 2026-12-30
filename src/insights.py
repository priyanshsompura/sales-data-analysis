"""Turn computed sales metrics into a report and evidence-based observations."""

from pathlib import Path

import pandas as pd


def _money(value: float | None) -> str:
    return "Not available" if value is None else f"{value:,.2f}"


def generate_insights(analysis: dict) -> tuple[list[str], list[str]]:
    """Build factual observations and recommendations from computed results."""
    metrics = analysis["metrics"]
    monthly = analysis["monthly"]
    products = analysis["products_by_quantity"]
    products_by_revenue = analysis["products_by_revenue"]
    cities = analysis["cities_by_revenue"]
    insights = [
        f"Cleaned sales revenue totals {_money(metrics['total_revenue'])} across "
        f"{metrics['valid_sales_rows']:,} valid sales rows."
    ]
    recommendations = []

    if metrics["total_orders"]:
        insights.append(
            f"There were {metrics['total_orders']:,} orders/transactions, measured "
            f"using {metrics['order_count_basis']}."
        )
    if metrics["total_products_sold"] is not None:
        insights.append(
            f"Recorded product volume was {metrics['total_products_sold']:,.0f} units."
        )
    if not products.empty:
        best = products.iloc[0]
        insights.append(
            f"Best-selling product by units was {best['product']} "
            f"({best['quantity']:,.0f} units)."
        )
        if len(products) > 1:
            lowest = products.iloc[-1]
            insights.append(
                f"Among products with recorded quantities, the lowest-volume product "
                f"was {lowest['product']} ({lowest['quantity']:,.0f} units)."
            )
            recommendations.append(
                f"Review the demand, availability, and promotion strategy for "
                f"{lowest['product']}; it had the lowest recorded unit sales."
            )
    elif not products_by_revenue.empty:
        best = products_by_revenue.iloc[0]
        insights.append(
            f"Top product by revenue was {best['product']} "
            f"({_money(float(best['revenue']))})."
        )

    if not products_by_revenue.empty:
        best = products_by_revenue.iloc[0]
        insights.append(
            f"Highest-revenue product was {best['product']} "
            f"({_money(float(best['revenue']))})."
        )

    if not cities.empty:
        best_city = cities.iloc[0]
        insights.append(
            f"Highest-revenue city was {best_city['city']} "
            f"({_money(float(best_city['revenue']))})."
        )
        if len(cities) > 1:
            lowest_city = cities.iloc[-1]
            insights.append(
                f"Lowest-revenue city in the available data was {lowest_city['city']} "
                f"({_money(float(lowest_city['revenue']))})."
            )
            recommendations.append(
                f"Investigate customer reach and local demand in {lowest_city['city']} "
                "before changing its marketing or inventory allocation."
            )

    if not monthly.empty:
        best_month = monthly.loc[monthly["revenue"].idxmax()]
        insights.append(
            f"Best-performing month by revenue was {best_month['month']} "
            f"({_money(float(best_month['revenue']))})."
        )
        if len(monthly) > 1:
            latest = monthly.iloc[-1]
            if pd.notna(latest["growth_percent"]):
                direction = "increased" if latest["growth_percent"] >= 0 else "decreased"
                insights.append(
                    f"Revenue {direction} by {abs(latest['growth_percent']):.1f}% "
                    f"from the previous month to {latest['month']}."
                )
                recommendations.append(
                    "Compare the latest month with the preceding month and investigate "
                    "the products and locations contributing to the observed change."
                )
    if not metrics["total_orders"]:
        recommendations.append(
            "Add an order or transaction ID column to measure order counts and "
            "average revenue per order reliably."
        )
    if len(insights) < 5:
        insights.append(
            "Some requested product, city, or monthly comparisons are unavailable "
            "because the CSV does not contain the required identifying columns."
        )
    if not recommendations:
        recommendations.append(
            "Collect consistent product, location, order, and date fields to support "
            "more targeted performance decisions."
        )
    return insights, recommendations


def _markdown_table(frame: pd.DataFrame, limit: int | None = 10) -> str:
    if frame.empty:
        return "_Not available: the source data does not contain the required fields._"
    display = frame.head(limit).copy() if limit is not None else frame.copy()
    for column in display.select_dtypes(include="number").columns:
        display[column] = display[column].map(
            lambda value: "Not available" if pd.isna(value) else f"{value:,.2f}"
        )
    headers = [str(column) for column in display.columns]
    rows = [
        "| " + " | ".join(str(value).replace("|", "\\|") for value in row) + " |"
        for row in display.itertuples(index=False, name=None)
    ]
    return (
        "| " + " | ".join(headers) + " |\n"
        + "| " + " | ".join("---" for _ in headers) + " |\n"
        + "\n".join(rows)
    )


def write_report(
    report_path: Path,
    data: pd.DataFrame,
    analysis: dict,
    cleaning_summary: dict,
    chart_names: list[str],
) -> tuple[list[str], list[str]]:
    """Write a Markdown report and return its observations and recommendations."""
    insights, recommendations = generate_insights(analysis)
    metrics = analysis["metrics"]
    quantity_text = (
        f"{metrics['total_products_sold']:,.0f}"
        if metrics["total_products_sold"] is not None
        else "Not available"
    )
    dates = (
        f"{data['order_date'].min().date()} to {data['order_date'].max().date()}"
        if "order_date" in data.columns
        else "Not available"
    )
    report = [
        "# Sales Data Analysis Report",
        "",
        "## Executive summary",
        "",
        f"- **Revenue:** {_money(metrics['total_revenue'])}",
        f"- **Orders/transactions:** {metrics['total_orders']:,} "
        f"({metrics['order_count_basis']})",
        f"- **Products sold:** {quantity_text} units",
        f"- **Valid sales rows:** {metrics['valid_sales_rows']:,}",
        f"- **Date range:** {dates}",
        "",
        "## Data quality",
        "",
        f"- Input rows: {cleaning_summary['input_rows']:,}",
        f"- Duplicate rows removed: {cleaning_summary['duplicate_rows_removed']:,}",
        f"- Invalid rows removed: {cleaning_summary['invalid_rows_removed']:,}",
        f"- Cleaned rows: {cleaning_summary['output_rows']:,}",
        f"- Missing cells before cleaning: {cleaning_summary['missing_cells_before']:,}",
        f"- Missing cells after cleaning: {cleaning_summary['missing_cells_after']:,}",
        "",
        "Rows with missing/invalid dates (when a date column exists), missing "
        "revenue, non-positive quantities, or negative prices/revenue are excluded. "
        "Revenue is calculated as quantity multiplied by unit price when needed. "
        "Month-over-month growth is withheld when either month spans less than "
        "50% of its calendar days in the observed transactions.",
        "",
        "## Monthly sales",
        "",
        _markdown_table(analysis["monthly"], limit=None),
        "",
        "## Top 10 products by units sold",
        "",
        _markdown_table(analysis["products_by_quantity"]),
        "",
        "## Top 10 products by revenue",
        "",
        _markdown_table(analysis["products_by_revenue"]),
        "",
        "## City-wise revenue",
        "",
        _markdown_table(analysis["cities_by_revenue"]),
        "",
        "## Category-wise revenue",
        "",
        _markdown_table(analysis["categories_by_revenue"]),
        "",
        "## Business insights",
        "",
    ]
    report.extend(f"{index}. {insight}" for index, insight in enumerate(insights, 1))
    report.extend(["", "## Recommendations", ""])
    report.extend(f"{index}. {item}" for index, item in enumerate(recommendations, 1))
    report.extend(["", "## Generated charts", ""])
    if chart_names:
        report.extend(f"- `outputs/charts/{name}`" for name in chart_names)
    else:
        report.append(
            "No charts could be generated; add the relevant date, product, city, "
            "or category columns to the source CSV."
        )
    report.extend(
        [
            "",
            "All findings above are calculated from the cleaned CSV files loaded for "
            "this run. Missing dimensions are not estimated.",
            "",
        ]
    )
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(report), encoding="utf-8")
    return insights, recommendations
