# Query: Qry Report Delivery vs Exited Entrepreneurs Summary

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Report Delivery vs Exited Entrepreneurs
- Qry

## Columns Selected

- Status
- Count([Qry Report Delivery vs Exited Entrepreneurs].[Entrepreneur ID])

## SQL

```sql
SELECT [Qry Report Delivery vs Exited Entrepreneurs].Status, Count([Qry Report Delivery vs Exited Entrepreneurs].[Entrepreneur ID]) FROM [Qry Report Delivery vs Exited Entrepreneurs]
```
