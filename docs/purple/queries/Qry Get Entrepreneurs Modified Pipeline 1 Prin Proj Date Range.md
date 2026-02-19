# Query: Qry Get Entrepreneurs Modified Pipeline 1 Prin Proj Date Range

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- ProcessStatus
- Entrepreneurs
- SubQry Get EPs Modified Pipeline 1 Prin Proj Date Range Crit

## Columns Selected

- [SubQry Get EPs Modified Pipeline 1 Prin Proj Date Range Crit].[Pipeline ID]
- Entrepreneurs.[Entrepreneur ID]
- [SubQry Get EPs Modified Pipeline 1 Prin Proj Date Range Crit].[First Day Step 8
- Entrepreneurs.[Date Record Created]
- ProcessStatus.[Step Number]

## Order By

Entrepreneurs.[Entrepreneur ID]

## SQL

```sql
SELECT [SubQry Get EPs Modified Pipeline 1 Prin Proj Date Range Crit].[Pipeline ID], Entrepreneurs.[Entrepreneur ID], [SubQry Get EPs Modified Pipeline 1 Prin Proj Date Range Crit].[First Day Step 8, Entrepreneurs.[Date Record Created], ProcessStatus.[Step Number] FROM [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus], [SubQry Get EPs Modified Pipeline 1 Prin Proj Date Range Crit]
```
