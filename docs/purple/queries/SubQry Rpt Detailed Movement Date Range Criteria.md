# Query: SubQry Rpt Detailed Movement Date Range Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneur

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur ID]
- [Entrepreneur Status History].[Date Status Changed]

## Where Clause

```
((([Entrepreneur Status History].[Date Status Changed])>=[Forms]![Frm Detailed M
```

## Order By

[Entrepreneur Status History].[Entrepreneur ID]

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur ID], [Entrepreneur Status History].[Date Status Changed] FROM [Entrepreneur Status History] WHERE ((([Entrepreneur Status History].[Date Status Changed])>=[Forms]![Frm Detailed M
```
