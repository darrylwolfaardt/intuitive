# Query: JB Qry Check the conversion

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales Brief Selection Marketing Products
- Principals Sales
- Sales Brief Selection Marketing
- Sales Brief
- Sales
- Products Sales

## Columns Selected

- [Sales Brief].[Date Created]
- Principal
- [Sales Brief].[Sales Brief Number]
- [Sales Brief Selection Marketing].[Sales Brief ID]
- [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID]
- [Sales Brief Selection Marketing].[BBBEE Pillar]
- Product
- [Sales Brief Selection Marketing Products].[Sponsorship Amount]
- [Sales Brief Selection Marketing Products].[Product ID]

## Order By

[Sales Brief Selection Marketing].[Sales Brief ID]

## SQL

```sql
SELECT [Sales Brief].[Date Created], [Principals Sales].Principal, [Sales Brief].[Sales Brief Number], [Sales Brief Selection Marketing].[Sales Brief ID], [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID], [Sales Brief Selection Marketing].[BBBEE Pillar], [Products Sales_1].Product, [Sales Brief Selection Marketing Products].[Sponsorship Amount], [Sales Brief Selection Marketing Products].[Product ID] FROM [Sales Brief], [Sales Brief Selection Marketing], [Sales Brief Selection Marketing Products], [Products Sales], [Principals Sales]
```
