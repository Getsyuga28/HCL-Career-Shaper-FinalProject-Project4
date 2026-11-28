# Power BI guide

Import `data/order_return_detail.csv` as the main fact table, `data/product_return_rates.csv`, `data/category_return_rates.csv`, `data/return_reasons.csv`, and `data/orphan_returns.csv` as prepared visual tables. Use date types for dates, whole numbers for quantities, and fixed decimals for money. Source data are synthetic.

Suggested DAX measures (table `order_return_detail`):

```DAX
Ordered Units = SUM(order_return_detail[quantity_ordered])
Returned Units = SUM(order_return_detail[quantity_returned])
Unit Return Rate = DIVIDE([Returned Units], [Ordered Units])
Returned Order Lines = SUM(order_return_detail[return_flag])
Order Line Return Rate = DIVIDE([Returned Order Lines], COUNTROWS(order_return_detail))
Gross Sales = SUM(order_return_detail[line_sales])
Refund Amount = SUM(order_return_detail[refund_amount])
Refund to Sales Rate = DIVIDE([Refund Amount], [Gross Sales])
Orphan Return Events = COUNTROWS(orphan_returns)
```

Dashboard: cards for unit return rate, returned units, refund amount, and orphan events; category bar chart by unit return rate; top-five reasons bar chart; product table with ordered/returned units, rate, and refund; slicers for order date and category; category-to-product drill-through. A ready-to-open HTML dashboard is also provided as `dashboard.html`. Save a `.pbix` beside it from Power BI Desktop if available.
