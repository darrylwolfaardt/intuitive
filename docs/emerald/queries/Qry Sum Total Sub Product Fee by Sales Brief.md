# Query: Qry Sum Total Sub Product Fee by Sales Brief

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales
- Sales Brief Sub Products

## Columns Selected

- [Sales Brief Sub Products].[Sales Brief ID]
- Sum([Sales Brief Sub Products].[Sponsorship Amount])

## SQL

```sql
SELECT [Sales Brief Sub Products].[Sales Brief ID], Sum([Sales Brief Sub Products].[Sponsorship Amount]) FROM [Sales Brief Sub Products]
```
