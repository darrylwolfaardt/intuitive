# Query: Qry Sum Total Billed by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur
- Entrepreneur Company Monthly Billings

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- Sum([Entrepreneur Company Monthly Billings].[Billing Amount])

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], Sum([Entrepreneur Company Monthly Billings].[Billing Amount]) FROM [Entrepreneur Company Monthly Billings], [Principal Project Pillars]
```
