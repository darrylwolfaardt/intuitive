# Query: Qry Get Last Pre-Ignition Month Name Year by Company

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Get Last Pre-Ignition Month Year by Company
- MonthLkUp

## Columns Selected

- [Qry Get Last Pre-Ignition Month Year by Company].[Entrepreneur Company ID]
- MonthLkUp.[Month Name]
- [Qry Get Last Pre-Ignition Month Year by Company].[Last Year]

## SQL

```sql
SELECT [Qry Get Last Pre-Ignition Month Year by Company].[Entrepreneur Company ID], MonthLkUp.[Month Name], [Qry Get Last Pre-Ignition Month Year by Company].[Last Year] FROM [MonthLkUp], [Qry Get Last Pre-Ignition Month Year by Company]
```
