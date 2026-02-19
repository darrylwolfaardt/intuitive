# Query: SubQry Rpt Companies Needs Replacement

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- Entrepreneur Company
- Entrepreneur
- Entrepreneur Company Principal Projects
- Products

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- [Principal Project Pillars].[Principal Project ID]
- [Entrepreneur Company Principal Projects].[Replacement Status]
- [Entrepreneur Company].[Company Name]
- Product
- [Entrepreneur Company Programme Years].[Programme Year]
- [Entrepreneur Company Programme Years].[Date Status Changed]
- [Entrepreneur Company Principal Projects].[Allocated Amount]
- [Principal Project Pillars].[BBBEE Pillar]

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Replacement Status])=\"Needs Repla
```

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], [Principal Project Pillars].[Principal Project ID], [Entrepreneur Company Principal Projects].[Replacement Status], [Entrepreneur Company].[Company Name], Products.Product, [Entrepreneur Company Programme Years].[Programme Year], [Entrepreneur Company Programme Years].[Date Status Changed], [Entrepreneur Company Principal Projects].[Allocated Amount], [Principal Project Pillars].[BBBEE Pillar] FROM [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Products], [Principal Project Pillars] WHERE ((([Entrepreneur Company Principal Projects].[Replacement Status])=\"Needs Repla
```
