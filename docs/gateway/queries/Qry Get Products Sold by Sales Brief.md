# Query: Qry Get Products Sold by Sales Brief

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Products Sales
- Products
- Sales Brief Selection Marketing Products

## Columns Selected

- [Sales Brief Selection Marketing Products].[Sales Brief ID]
- [Sales Brief Selection Marketing Products].[Product ID]
- Product

## SQL

```sql
SELECT [Sales Brief Selection Marketing Products].[Sales Brief ID], [Sales Brief Selection Marketing Products].[Product ID], [Products Sales].Product FROM [Products Sales], [Sales Brief Selection Marketing Products]
```
