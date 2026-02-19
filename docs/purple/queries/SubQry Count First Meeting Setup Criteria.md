# Query: SubQry Count First Meeting Setup Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneurs
- Delivery Locations

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur Status ID]
- [Delivery Locations].[Delivery Location]
- OwnedBy
- [Entrepreneur Status History].[Status Modified By]
- [Entrepreneur Status History].[Date Status Changed]
- [Entrepreneur Status History].[Process Status ID]

## Where Clause

```
((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Reports Date
```

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur Status ID], [Delivery Locations].[Delivery Location], Entrepreneurs.OwnedBy, [Entrepreneur Status History].[Status Modified By], [Entrepreneur Status History].[Date Status Changed], [Entrepreneur Status History].[Process Status ID] FROM [Entrepreneurs], [Entrepreneur Status History], [Delivery Locations] WHERE ((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Reports Date
```
