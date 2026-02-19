# Query: SubQry Get EPs Modified Pipeline 1 Prin Proj Date Range Crit

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Entrepreneur Company
- Entrepreneur
- ProcessStatus
- Entrepreneur Company Programme Years
- Entrepreneurs

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur ID]
- Entrepreneurs.[Pipeline ID]
- [Principal Project Pillars].[Principal Project ID]
- Min([Entrepreneur Status History].[Date Status Changed])

## Where Clause

```
(((ProcessStatus.[Step Number])=8))
```

## Order By

[Entrepreneur Status History].[Entrepreneur ID]

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur ID], Entrepreneurs.[Pipeline ID], [Principal Project Pillars].[Principal Project ID], Min([Entrepreneur Status History].[Date Status Changed]) FROM [Entrepreneur Status History], [ProcessStatus], [Entrepreneurs], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars] WHERE (((ProcessStatus.[Step Number])=8))
```
