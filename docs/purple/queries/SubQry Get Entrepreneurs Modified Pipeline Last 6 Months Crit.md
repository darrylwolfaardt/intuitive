# Query: SubQry Get Entrepreneurs Modified Pipeline Last 6 Months Crit

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneur
- ProcessStatus
- Entrepreneurs

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur ID]
- Entrepreneurs.[Pipeline ID]
- Min([Entrepreneur Status History].[Date Status Changed])

## Where Clause

```
(((ProcessStatus.[Step Number])=8))
```

## Order By

[Entrepreneur Status History].[Entrepreneur ID]

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur ID], Entrepreneurs.[Pipeline ID], Min([Entrepreneur Status History].[Date Status Changed]) FROM [Entrepreneur Status History], [ProcessStatus], [Entrepreneurs] WHERE (((ProcessStatus.[Step Number])=8))
```
