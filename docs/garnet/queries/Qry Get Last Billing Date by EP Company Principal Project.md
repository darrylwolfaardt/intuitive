# Query: Qry Get Last Billing Date by EP Company Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company Monthly Billings

## Columns Selected

- [Entrepreneur Company Monthly Billings].[Entrepreneur Company Principal Project 
- Max([Entrepreneur Company Monthly Billings].[Billing Date])

## SQL

```sql
SELECT [Entrepreneur Company Monthly Billings].[Entrepreneur Company Principal Project , Max([Entrepreneur Company Monthly Billings].[Billing Date]) FROM [Entrepreneur Company Monthly Billings]
```
