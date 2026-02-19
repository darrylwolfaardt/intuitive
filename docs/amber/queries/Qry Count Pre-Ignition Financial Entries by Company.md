# Query: Qry Count Pre-Ignition Financial Entries by Company

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Pre Ignition Financials
- Entrepreneur

## Columns Selected

- [Entrepreneur Company Pre Ignition Financials].[Entrepreneur Company ID]
- Count([Entrepreneur Company Pre Ignition Financials].[Pre Ignition ID])

## SQL

```sql
SELECT [Entrepreneur Company Pre Ignition Financials].[Entrepreneur Company ID], Count([Entrepreneur Company Pre Ignition Financials].[Pre Ignition ID]) FROM [Entrepreneur Company Pre Ignition Financials]
```
