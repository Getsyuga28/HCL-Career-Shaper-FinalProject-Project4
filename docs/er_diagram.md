# Logical data model

```mermaid
erDiagram
    ORDERS ||--o{ RETURNS : order_line_id
    ORDERS { string order_line_id PK string order_id date order_date string product_id string product_name string category int quantity_ordered decimal unit_price decimal line_sales }
    RETURNS { string return_id PK string order_line_id FK_logical date return_date int quantity_returned string reason decimal refund_amount }
```

The logical join is one order line to zero or more return events. The FK is deliberately not enforced physically so orphan rows can be loaded and reported.
