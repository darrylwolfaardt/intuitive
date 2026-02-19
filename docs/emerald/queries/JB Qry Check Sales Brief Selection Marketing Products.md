# Query: JB Qry Check Sales Brief Selection Marketing Products

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales Brief Selection Marketing
- Sales
- Sales Brief Selection Marketing Products

## Columns Selected

- [Sales Brief Selection Marketing].[Sales Brief ID]
- [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID]
- [Sales Brief Selection Marketing].[BBBEE Pillar]
- [Sales Brief Selection Marketing].[Minimum Companies Required]
- [Sales Brief Selection Marketing Products].[Sales Brief Selection Marketing ID]
- [Sales Brief Selection Marketing Products].[Product ID]
- [Sales Brief Selection Marketing Products].[Sponsorship Amount]
- [Sales Brief Selection Marketing Products].[Sales Brief ID]

## Order By

[Sales Brief Selection Marketing].[Sales Brief ID]

## SQL

```sql
SELECT [Sales Brief Selection Marketing].[Sales Brief ID], [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [Sales Brief Selection Marketing].[BBBEE Pillar], [Sales Brief Selection Marketing].[Minimum Companies Required], [Sales Brief Selection Marketing Products].[Sales Brief Selection Marketing ID], [Sales Brief Selection Marketing Products].[Product ID], [Sales Brief Selection Marketing Products].[Sponsorship Amount], [Sales Brief Selection Marketing Products].[Sales Brief ID] FROM [Sales Brief Selection Marketing], [Sales Brief Selection Marketing Products]
```
