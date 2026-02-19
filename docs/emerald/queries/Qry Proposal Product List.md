# Query: Qry Proposal Product List

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Proposal Products
- Products Proposal
- Proposal

## Columns Selected

- [Proposal Products].[Proposal Products ID]
- [Proposal Products].[Proposal ID]
- Product
- [Proposal Products].[Product ID]

## SQL

```sql
SELECT [Proposal Products].[Proposal Products ID], [Proposal Products].[Proposal ID], [Products Proposal].Product, [Proposal Products].[Product ID] FROM [Proposal Products], [Products Proposal]
```
