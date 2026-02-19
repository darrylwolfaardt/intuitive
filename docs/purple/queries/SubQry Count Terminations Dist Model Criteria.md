# Query: SubQry Count Terminations Dist Model Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneurs

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur Status ID]
- Entrepreneurs.[Delivery Location ID]
- Entrepreneurs.[Distribution Model ID]
- [Entrepreneur Status History].[Date Status Changed]
- [Entrepreneur Status History].[Process Status ID]

## Where Clause

```
(((Entrepreneurs.[Distribution Model ID])=Forms![Frm Reports Date Distribution M
```

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur Status ID], Entrepreneurs.[Delivery Location ID], Entrepreneurs.[Distribution Model ID], [Entrepreneur Status History].[Date Status Changed], [Entrepreneur Status History].[Process Status ID] FROM [Entrepreneurs], [Entrepreneur Status History] WHERE (((Entrepreneurs.[Distribution Model ID])=Forms![Frm Reports Date Distribution M
```
