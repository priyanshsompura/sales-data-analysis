"""Normalize sales columns and remove unusable or duplicate records."""

import re

import pandas as pd


COLUMN_ALIASES = {
    "order_date": ("order date", "invoice date", "transaction date", "date"),
    "product": ("product", "product name", "item", "description"),
    "quantity": ("quantity ordered", "quantity", "qty", "units sold", "units"),
    "unit_price": ("price each", "unit price", "unitprice", "price"),
    "revenue": ("sales", "revenue", "total sales", "amount", "total"),
    "order_id": (
        "order id",
        "invoice no",
        "invoice",
        "transaction id",
        "order number",
    ),
    "city": ("city", "town"),
    "category": ("product category", "category", "product line", "product type"),
}


def _normalize_name(name: object) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(name).strip().lower()).strip()


def _find_columns(columns: pd.Index) -> dict[str, str]:
    normalized = {
        _normalize_name(column).replace(" ", ""): str(column) for column in columns
    }
    found = {}
    for target, aliases in COLUMN_ALIASES.items():
        for alias in aliases:
            key = alias.replace(" ", "")
            if key in normalized:
                found[target] = normalized[key]
                break
    return found


def _to_numeric(series: pd.Series) -> pd.Series:
    cleaned = series.astype("string").str.replace(r"[$,]", "", regex=True).str.strip()
    return pd.to_numeric(cleaned, errors="coerce")


def clean_sales_data(raw_data: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Return a cleaned frame and a summary of the applied cleaning steps."""
    if raw_data.empty:
        raise ValueError("The input dataset has no rows.")

    missing_before = int(raw_data.isna().sum().sum())
    duplicate_columns = [column for column in raw_data.columns if column != "source_file"]
    without_duplicates = raw_data.drop_duplicates(subset=duplicate_columns).copy()
    duplicate_rows = len(raw_data) - len(without_duplicates)

    source_columns = _find_columns(without_duplicates.columns)
    data = without_duplicates.copy()
    for target, source in source_columns.items():
        if target != source:
            data[target] = data[source]

    address_column = next(
        (
            str(column)
            for column in data.columns
            if _normalize_name(column) == "purchase address"
        ),
        None,
    )
    if "city" not in source_columns and address_column is not None:
        address_parts = data[address_column].astype("string").str.rsplit(",", n=2)
        data["city"] = address_parts.str[1].str.strip()
        source_columns["city"] = address_column

    for column in ("product", "city", "category"):
        if column in data.columns:
            values = data[column].astype("string").str.strip()
            data[column] = values.mask(values.eq(""), pd.NA)

    available_numeric = [name for name in ("quantity", "unit_price", "revenue") if name in data]
    for column in available_numeric:
        data[column] = _to_numeric(data[column])

    if "revenue" not in data.columns:
        if {"quantity", "unit_price"}.issubset(data.columns):
            data["revenue"] = data["quantity"] * data["unit_price"]
        else:
            raise ValueError(
                "Could not find a revenue/sales column or both quantity and unit "
                "price columns. Check the CSV headers."
            )
    elif {"quantity", "unit_price"}.issubset(data.columns):
        derived_revenue = data["quantity"] * data["unit_price"]
        data["revenue"] = data["revenue"].fillna(derived_revenue)

    if "order_date" in data.columns:
        data["order_date"] = pd.to_datetime(
            data["order_date"], errors="coerce", format="mixed"
        )

    invalid = data["revenue"].isna()
    if "quantity" in data.columns:
        invalid |= data["quantity"].notna() & (data["quantity"] <= 0)
    if "unit_price" in data.columns:
        invalid |= data["unit_price"].notna() & (data["unit_price"] < 0)
    invalid |= data["revenue"] < 0
    if "order_date" in data.columns:
        invalid |= data["order_date"].isna()
    invalid_rows = int(invalid.sum())
    data = data.loc[~invalid].copy()

    if data.empty:
        raise ValueError(
            "No valid sales rows remain after cleaning. Check the date, revenue, "
            "quantity, and price columns in the CSV."
        )

    if "quantity" in data.columns:
        data["quantity"] = data["quantity"].astype("float64")
    if "unit_price" in data.columns:
        data["unit_price"] = data["unit_price"].astype("float64")
    data["revenue"] = data["revenue"].astype("float64")
    if "order_date" in data.columns:
        data["order_date"] = pd.to_datetime(data["order_date"])

    summary = {
        "input_rows": len(raw_data),
        "duplicate_rows_removed": duplicate_rows,
        "invalid_rows_removed": invalid_rows,
        "output_rows": len(data),
        "missing_cells_before": missing_before,
        "missing_cells_after": int(data.isna().sum().sum()),
        "recognized_columns": sorted(source_columns),
        "has_order_date": "order_date" in data.columns,
    }
    return data.reset_index(drop=True), summary
