# Query: SubQry Rpt Detailed Movement Pipeline Date Range Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneur
- ProcessStatus

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur ID]
- [Entrepreneur Status History].[Date Status Changed]
- ProcessStatus.[Step Number]

## Where Clause

```
((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Detailed Mov
```

## Order By

[Entrepreneur Status History].[Entrepreneur ID]

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur ID], [Entrepreneur Status History].[Date Status Changed], ProcessStatus.[Step Number] FROM [Entrepreneur Status History], [ProcessStatus] WHERE ((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Detailed Mov
```
