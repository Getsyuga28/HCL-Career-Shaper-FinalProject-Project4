# Data quality report

Synthetic data generated with fixed seed 20261128 for fictional retailer, calendar 2025. `orders.csv` grain is one row per order line; `returns.csv` grain is one row per return event. Repeated return events are summed before joining so sales are not duplicated. Partial returns count by units in the primary return rate. Matched quantities and refunds are capped at ordered units and line sales. Orphans are exported separately and excluded from rates.

| Check | Result |
|---|---:|
| Order lines | 2,833 |
| Return events | 425 |
| Orphan events | 1 |
| Duplicate order-line IDs | 0 |
| Partial-return lines | 41 |
| Repeated-event lines | 16 |
| Acceptance checks | 7/7 PASS |

See `data/validation_checks.csv` and `data/orphan_returns.csv` for row-level checks/exceptions.
