# Project 4 — Product Returns and Refund Analysis

## Problem
Analyze a fictional retailer's returns and refunds; calculate product/category rates, rank reasons, and report return events without matching orders. No real source tables were supplied, so this package contains a seeded synthetic teaching dataset, not company observations.

## KPI definitions
- Unit return rate (primary) = matched returned units / ordered units; partial returns are proportional.
- Order-line return rate = order lines with at least one returned unit / all order lines.
- Refund amount is capped at order-line sales when multiple events are combined.
- Orphans are return rows without an order line; excluded from rates and reported separately.

## Deliverables
- `data/`: source tables, merged fact, product/category/reason outputs, orphan report, KPI summary, and validation results.
- `scripts/`: Python analysis pipeline.
- `oracle_sql/`: Oracle DDL/views/queries and SQL*Loader controls.
- `dashboard.html`: interactive offline dashboard with product/category filter.
- `docs/`: ER diagram, Power BI build guide, insights, and data-quality report.

Run `python scripts/analyze_returns.py`; open `dashboard.html`; follow `oracle_sql/README_load.md` for Oracle. The checks in `data/validation_checks.csv` cover orphans, partial and repeated returns, rate reconciliation, and the top-five reasons.

## Limitation
Power BI Desktop was unavailable, so no native `.pbix` is included. The dashboard is usable as HTML, and `docs/power_bi_guide.md` supplies the measures and build layout for saving a `.pbix` in Power BI Desktop.

## Basic dashboard.html showcase
https://youtu.be/Ws9xZITeEQM
