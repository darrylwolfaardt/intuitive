# Query: Qry Sum Total Sponsorship By Sales Brief Pillar

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales
- Sales Brief Selection Marketing Products

## Columns Selected

- [Sales Brief Selection Marketing Products].[Sales Brief ID]
- [Sales Brief Selection Marketing Products].[BBBEE Pillar]
- Sum([Sales Brief Selection Marketing Products].[Sponsorship Amount])

## SQL

```sql
SELECT [Sales Brief Selection Marketing Products].[Sales Brief ID], [Sales Brief Selection Marketing Products].[BBBEE Pillar], Sum([Sales Brief Selection Marketing Products].[Sponsorship Amount]) FROM [Sales Brief Selection Marketing Products]
```
