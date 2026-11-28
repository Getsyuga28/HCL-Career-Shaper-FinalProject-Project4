-- Product/category rates
SELECT * FROM v_product_return_rates ORDER BY unit_return_rate DESC,returned_units DESC;
SELECT * FROM v_category_return_rates ORDER BY unit_return_rate DESC;
-- Top 5 matched return reasons
SELECT r.reason,SUM(r.quantity_returned) returned_units,SUM(r.refund_amount) refund_amount FROM returns r JOIN orders o ON o.order_line_id=r.order_line_id GROUP BY r.reason ORDER BY returned_units DESC FETCH FIRST 5 ROWS ONLY;
-- Orphans are excluded from KPI views
SELECT r.* FROM returns r LEFT JOIN orders o ON o.order_line_id=r.order_line_id WHERE o.order_line_id IS NULL;
-- Repeated return events (multiple rows on an order line)
SELECT order_line_id,COUNT(*) event_count,SUM(quantity_returned) raw_qty FROM returns GROUP BY order_line_id HAVING COUNT(*)>1;
-- Unexpected over-returns (expected empty on fixture)
SELECT r.order_line_id,o.quantity_ordered,SUM(r.quantity_returned) raw_qty FROM returns r JOIN orders o ON o.order_line_id=r.order_line_id GROUP BY r.order_line_id,o.quantity_ordered HAVING SUM(r.quantity_returned)>o.quantity_ordered;
-- Reconciliation controls
SELECT SUM(quantity_ordered) ordered_units,SUM(quantity_returned) returned_units,ROUND(SUM(quantity_returned)/NULLIF(SUM(quantity_ordered),0),6) unit_return_rate,SUM(line_sales) gross_sales,SUM(refund_amount) refund_amount FROM v_order_return_detail;
