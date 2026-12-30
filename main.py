"""Run the complete sales data analysis pipeline."""

from pathlib import Path
import sys

from src.analysis import analyze_sales
from src.data_cleaning import clean_sales_data
from src.data_loader import load_raw_data
from src.insights import write_report
from src.visualization import generate_charts


PROJECT_DIR = Path(__file__).resolve().parent


def main() -> int:
    raw_dir = PROJECT_DIR / "data" / "raw"
    processed_dir = PROJECT_DIR / "data" / "processed"
    charts_dir = PROJECT_DIR / "outputs" / "charts"
    report_path = PROJECT_DIR / "outputs" / "reports" / "analysis_report.md"

    try:
        raw_data = load_raw_data(raw_dir)
        cleaned_data, cleaning_summary = clean_sales_data(raw_data)
        processed_dir.mkdir(parents=True, exist_ok=True)
        cleaned_data.to_csv(processed_dir / "cleaned_sales_data.csv", index=False)

        analysis = analyze_sales(cleaned_data)
        chart_names = generate_charts(analysis, charts_dir)
        insights, _ = write_report(
            report_path, cleaned_data, analysis, cleaning_summary, chart_names
        )
    except (FileNotFoundError, OSError, RuntimeError, ValueError) as exc:
        print(f"Sales analysis failed: {exc}", file=sys.stderr)
        return 1

    print(f"Loaded {len(raw_data):,} rows from {raw_data['source_file'].nunique()} CSV file(s).")
    print(f"Cleaned dataset: {processed_dir / 'cleaned_sales_data.csv'}")
    print(f"Analysis report: {report_path}")
    print(f"Charts generated: {len(chart_names)}")
    print("\nBusiness insights:")
    for insight in insights:
        print(f"- {insight}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
