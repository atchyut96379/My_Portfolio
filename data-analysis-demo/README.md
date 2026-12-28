# Sales Data Analysis

Python workflow that reads a supplied sales CSV and calculates order count, revenue, average order value, and leading regions and products.

## Skills shown

- CSV data loading
- Aggregations by region, product and month
- Summary report generation
- Chart export with matplotlib

## Run

From the repository root:

```powershell
cd data-analysis-demo
python -m pip install -r requirements.txt
python analyze.py
```

## Output

- `output/report.txt` — text summary of the calculated results
- `output/summary_chart.png` — bar chart of revenue by region

## Verified sample results

- Total orders: 15
- Total revenue: $15,850.00
- Average order value: $1,056.67
- Top region: North ($4,290.00)
- Top product: Widget A ($7,150.00)
