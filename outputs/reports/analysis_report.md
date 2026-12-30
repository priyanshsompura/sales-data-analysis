# Sales Data Analysis Report

## Executive summary

- **Revenue:** 34,465,537.94
- **Orders/transactions:** 178,437 (distinct order IDs)
- **Products sold:** 208,812 units
- **Valid sales rows:** 185,686
- **Date range:** 2019-01-01 to 2020-01-01

## Data quality

- Input rows: 186,850
- Duplicate rows removed: 1,162
- Invalid rows removed: 2
- Cleaned rows: 185,686
- Missing cells before cleaning: 3,270
- Missing cells after cleaning: 0

Rows with missing/invalid dates (when a date column exists), missing revenue, non-positive quantities, or negative prices/revenue are excluded. Revenue is calculated as quantity multiplied by unit price when needed. Month-over-month growth is withheld when either month spans less than 50% of its calendar days in the observed transactions.

## Monthly sales

| month | revenue | orders | quantity | date_coverage_percent | growth_percent |
| --- | --- | --- | --- | --- | --- |
| 2019-01 | 1,812,742.87 | 9,262.00 | 10,852.00 | 100.00 | Not available |
| 2019-02 | 2,200,078.08 | 11,496.00 | 13,431.00 | 100.00 | 21.37 |
| 2019-03 | 2,804,973.35 | 14,549.00 | 16,979.00 | 100.00 | 27.49 |
| 2019-04 | 3,389,217.98 | 17,528.00 | 20,536.00 | 100.00 | 20.83 |
| 2019-05 | 3,150,616.23 | 15,836.00 | 18,653.00 | 100.00 | -7.04 |
| 2019-06 | 2,576,280.15 | 12,989.00 | 15,234.00 | 100.00 | -18.23 |
| 2019-07 | 2,646,461.32 | 13,761.00 | 16,054.00 | 100.00 | 2.72 |
| 2019-08 | 2,241,083.37 | 11,484.00 | 13,429.00 | 100.00 | -15.32 |
| 2019-09 | 2,094,465.69 | 11,202.00 | 13,091.00 | 100.00 | -6.54 |
| 2019-10 | 3,734,777.86 | 19,436.00 | 22,669.00 | 100.00 | 78.32 |
| 2019-11 | 3,197,875.05 | 16,859.00 | 19,769.00 | 100.00 | -14.38 |
| 2019-12 | 4,608,295.70 | 24,004.00 | 28,074.00 | 100.00 | 44.10 |
| 2020-01 | 8,670.29 | 31.00 | 41.00 | 3.23 | Not available |

## Top 10 products by units sold

| product | quantity |
| --- | --- |
| AAA Batteries (4-pack) | 30,986.00 |
| AA Batteries (4-pack) | 27,615.00 |
| USB-C Charging Cable | 23,931.00 |
| Lightning Charging Cable | 23,169.00 |
| Wired Headphones | 20,524.00 |
| Apple Airpods Headphones | 15,637.00 |
| Bose SoundSport Headphones | 13,430.00 |
| 27in FHD Monitor | 7,541.00 |
| iPhone | 6,847.00 |
| 27in 4K Gaming Monitor | 6,239.00 |

## Top 10 products by revenue

| product | revenue |
| --- | --- |
| Macbook Pro Laptop | 8,032,500.00 |
| iPhone | 4,792,900.00 |
| ThinkPad Laptop | 4,127,958.72 |
| Google Phone | 3,317,400.00 |
| 27in 4K Gaming Monitor | 2,433,147.61 |
| 34in Ultrawide Monitor | 2,352,898.08 |
| Apple Airpods Headphones | 2,345,550.00 |
| Flatscreen TV | 1,443,900.00 |
| Bose SoundSport Headphones | 1,342,865.70 |
| 27in FHD Monitor | 1,131,074.59 |

## City-wise revenue

| city | revenue |
| --- | --- |
| San Francisco | 8,254,743.55 |
| Los Angeles | 5,448,304.28 |
| New York City | 4,661,867.14 |
| Boston | 3,658,627.65 |
| Atlanta | 2,794,199.07 |
| Dallas | 2,765,373.96 |
| Seattle | 2,745,046.02 |
| Portland | 2,319,331.94 |
| Austin | 1,818,044.33 |

## Category-wise revenue

_Not available: the source data does not contain the required fields._

## Business insights

1. Cleaned sales revenue totals 34,465,537.94 across 185,686 valid sales rows.
2. There were 178,437 orders/transactions, measured using distinct order IDs.
3. Recorded product volume was 208,812 units.
4. Best-selling product by units was AAA Batteries (4-pack) (30,986 units).
5. Among products with recorded quantities, the lowest-volume product was LG Dryer (646 units).
6. Highest-revenue product was Macbook Pro Laptop (8,032,500.00).
7. Highest-revenue city was San Francisco (8,254,743.55).
8. Lowest-revenue city in the available data was Austin (1,818,044.33).
9. Best-performing month by revenue was 2019-12 (4,608,295.70).

## Recommendations

1. Review the demand, availability, and promotion strategy for LG Dryer; it had the lowest recorded unit sales.
2. Investigate customer reach and local demand in Austin before changing its marketing or inventory allocation.

## Generated charts

- `outputs/charts/monthly_sales_trend.png`
- `outputs/charts/monthly_revenue_comparison.png`
- `outputs/charts/top_10_products.png`
- `outputs/charts/city_wise_sales.png`
- `outputs/charts/sales_performance.png`

All findings above are calculated from the cleaned CSV files loaded for this run. Missing dimensions are not estimated.
