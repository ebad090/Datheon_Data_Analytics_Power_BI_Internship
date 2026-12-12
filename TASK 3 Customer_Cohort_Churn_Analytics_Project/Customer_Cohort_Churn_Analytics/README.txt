# Customer Cohort & Churn Analytics

## Files
- `telco_churn_cleaned.csv`: cleaned data for Power BI / analysis.
- `Telco_Churn_Analysis.xlsx`: summary and analysis tables, including cleaned data.
- `Interactive_Churn_Dashboard.html`: interactive Plotly dashboard (open in a web browser; internet is needed to load Plotly.js from CDN).
- `Customer_Churn_Analysis_Report.pdf`: findings, tables, recommendations and limitations.
- `PowerBI_DAX_Measures.txt`: DAX measures and tenure-group calculated column.
- `analyze_telco_churn.py`: reproducible Python analysis starter script.

## Dataset summary
- Customers: 7,043
- Churned: 1,869
- Retained: 5,174
- Overall churn rate: 26.54%
- Blank `TotalCharges` values converted to numeric missing values and filled with `tenure * MonthlyCharges` (11 rows).

## Run the Python script
1. Keep `telco_customer_churn.csv` in the same folder as `analyze_telco_churn.py`.
2. Install packages: `python -m pip install pandas plotly`.
3. Run: `python analyze_telco_churn.py`.

## Build the Power BI report
1. Open Power BI Desktop → Get Data → Text/CSV.
2. Select `telco_churn_cleaned.csv`.
3. In Model/Data view, create the measures in `PowerBI_DAX_Measures.txt`.
4. Add Card visuals for Total Customers, Churned Customers, Churn Rate and Retention Rate.
5. Add bar charts for Churn Rate by Contract, Payment Method, Internet Service and Monthly Charge Band.
6. Add a Matrix with Tenure Group as rows and Churn as columns; use customer count and retention/churn measures as values. Add slicers for Contract, PaymentMethod, InternetService and Tenure Group.
7. Format rate measures as Percentage.

## Important interpretation note
Tenure groups are current-tenure snapshot segments. They are not true acquisition-month cohorts because the supplied file has no signup dates or month-by-month snapshots. Segment churn rates are observed proportions, not individual churn predictions.
