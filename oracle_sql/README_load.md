# Oracle load

Run `01_schema_and_views.sql`, then from the folder containing the CSVs and `.ctl` files run:

```text
sqlldr USER/PASSWORD@SERVICE control=orders.ctl log=orders.log bad=orders.bad
sqlldr USER/PASSWORD@SERVICE control=returns.ctl log=returns.log bad=returns.bad
```

Load orders first. Execute `02_analysis_queries.sql` to validate rates and identify orphan rows. If SQL*Loader CSV syntax differs in your Oracle release, use SQL Developer's CSV import wizard with the same column order and ISO date mask.
