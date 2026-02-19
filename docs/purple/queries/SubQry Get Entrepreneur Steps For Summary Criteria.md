# Query: SubQry Get Entrepreneur Steps For Summary Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]
- Entrepreneurs.[Delivery Location ID]
- OwnedBy
- [Entrepreneur Status History].[Date Status Changed]
- ProcessStatus.[Step Number]
- [Entrepreneur Status History].[Process Status ID]

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Reports Date Dialog]![Star
```

## Order By

Entrepreneurs.[Entrepreneur ID], ProcessStatus.[Step Number]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], Entrepreneurs.[Delivery Location ID], Entrepreneurs.OwnedBy, [Entrepreneur Status History].[Date Status Changed], ProcessStatus.[Step Number], [Entrepreneur Status History].[Process Status ID] FROM [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus] WHERE (((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Reports Date Dialog]![Star
```
