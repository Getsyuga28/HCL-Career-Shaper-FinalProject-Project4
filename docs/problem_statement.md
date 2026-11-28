# Problem statement and KPI definitions

Retail teams need to see which product lines and categories generate returns, why customers return items, and whether return events reconcile to orders. The analysis combines order-line sales with return-event detail without inflating sales when multiple events belong to one order line.

## Questions

1. What share of ordered units are returned by product and category?
2. Which five reasons account for the most matched returned units?
3. How many return events have no matching order line?
4. Do partial returns, repeated events, and unmatched rows affect calculations correctly?

## KPI definitions

- Primary unit return rate = matched returned units / ordered units.
- Order-line return rate = order lines with returned units / all order lines.
- Refund-to-sales rate = matched refund amount / gross line sales.
- Reason ranking = matched returned units by return reason.
- Orphan = return event whose order-line key is absent from the order source.

The fixture contains 2,833 order lines and 425 return events. It is deterministic synthetic teaching data, not real company information.
