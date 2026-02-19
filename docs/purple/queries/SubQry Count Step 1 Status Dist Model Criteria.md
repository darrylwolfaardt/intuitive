# Query: SubQry Count Step 1 Status Dist Model Criteria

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
- Entrepreneurs.[Delivery Location ID]
- Entrepreneurs.[Distribution Model ID]
- [Entrepreneur Status History].[Date Status Changed]
- ProcessStatus.[Step Number]
- Status

## Where Clause

```
(((Entrepreneurs.[Distribution Model ID])=Forms![Frm Reports Date Distribution M
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Delivery Location ID], Entrepreneurs.[Distribution Model ID], [Entrepreneur Status History].[Date Status Changed], ProcessStatus.[Step Number], ProcessStatus.Status FROM [ProcessStatus], [Entrepreneurs], [Entrepreneur Status History] WHERE (((Entrepreneurs.[Distribution Model ID])=Forms![Frm Reports Date Distribution M
```
