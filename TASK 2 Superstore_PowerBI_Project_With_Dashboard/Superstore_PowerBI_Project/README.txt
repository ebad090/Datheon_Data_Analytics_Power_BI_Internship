# Superstore Executive Sales & Profit Dashboard — Power BI starter project

## Dataset and cleaning
- Source rows retained: 9,994
- Source file contained 800 trailing malformed rows containing only `Yes` and an Order ID. These were excluded because they do not contain valid transaction fields.
- Valid transaction rows: 9,994; duplicate full records after cleaning: 0
- Date range: 03 Jan 2015 to 30 Dec 2018
- Missing values in retained transaction rows: 11

## Verified headline figures (from retained rows)
- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Total Orders: 5,009
- Unique Customers: 793
- Quantity: 37,873
- Profit Margin: 12.47%

## Files
- `Superstore_Clean.csv`: cleaned transaction table.
- `FactOrders.csv`: fact table with dimension keys.
- `DimCustomer.csv`, `DimProduct.csv`, `DimGeography.csv`, `DimShipMode.csv`, `DimDate.csv`: dimension tables.
- `DAX_Measures.txt`: core DAX measures.
- `PowerQuery_M_Starter.txt`: starter Power Query M script (update file path).
- `Executive_Dashboard_Report.pdf`: exported executive report.
- PNG charts: used in the PDF and available for reference.

## Recommended model relationships
Create one-to-many, single-direction relationships from each dimension to FactOrders:
- DimDate[DateKey] (1) -> FactOrders[DateKey] (*)
- DimCustomer[CustomerKey] (1) -> FactOrders[CustomerKey] (*)
- DimProduct[ProductKey] (1) -> FactOrders[ProductKey] (*)
- DimGeography[GeographyKey] (1) -> FactOrders[GeographyKey] (*)
- DimShipMode[ShipModeKey] (1) -> FactOrders[ShipModeKey] (*)

Mark `DimDate` as the date table using `DimDate[Date]`. Sort `DimDate[Month]` by `DimDate[Month Number]`, and `DimDate[Year Month]` by `DimDate[Year Month Sort]`.

## Suggested report pages
1. Executive Overview: Sales, Profit, Orders, Profit Margin cards; monthly sales line chart; region sales bar chart; category treemap; date and region slicers.
2. Regional & Category Analysis: region and category performance, sub-category sales/profit matrix.
3. Product Profitability: product table/matrix with Sales, Profit, Quantity, Profit Margin; conditional formatting to highlight loss-making products.

## Important Power BI note
This package contains cleaned/import-ready data, the star-schema tables, DAX, a report PDF and setup instructions. A native `.pbix` file must be created and saved in Power BI Desktop; this runtime cannot author or verify Microsoft's proprietary PBIX format. Import the provided tables and follow the relationship instructions, then save as `.pbix`.
