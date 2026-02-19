# Query: SubQry Count Terminations Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneurs

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur Status ID]
- OwnedBy
- [Entrepreneur Status History].[Date Status Changed]
- [Entrepreneur Status History].[Process Status ID]

## Where Clause

```
((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Reports Date
```

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur Status ID], Entrepreneurs.OwnedBy, [Entrepreneur Status History].[Date Status Changed], [Entrepreneur Status History].[Process Status ID] FROM [Entrepreneurs], [Entrepreneur Status History] WHERE ((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Reports Date
```
