# Query: SubQry Count Step 1 Status Criteria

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
- [Entrepreneur Status History].[Date Status Changed]
- ProcessStatus.[Step Number]
- Status

## Where Clause

```
((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Reports Date
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], [Entrepreneur Status History].[Date Status Changed], ProcessStatus.[Step Number], ProcessStatus.Status FROM [ProcessStatus], [Entrepreneurs], [Entrepreneur Status History] WHERE ((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Reports Date
```
