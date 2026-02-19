# Query: Qry SubRpt Finance Programme Fees

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales
- Sales Brief Selection Marketing Products
- Products Sales

## Columns Selected

- [Sales Brief Selection Marketing Products].[Sales Brief ID]
- [Sales Brief Selection Marketing Products].[BBBEE Pillar]
- Product
- [Sales Brief Selection Marketing Products].[Sponsorship Amount]

## SQL

```sql
SELECT [Sales Brief Selection Marketing Products].[Sales Brief ID], [Sales Brief Selection Marketing Products].[BBBEE Pillar], [Products Sales].Product, [Sales Brief Selection Marketing Products].[Sponsorship Amount] FROM [Sales Brief Selection Marketing Products], [Products Sales]
```
