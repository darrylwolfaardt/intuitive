# Query: Qry Get Entrepreneurs Modified Pipeline Date Range

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- SubQry Get Entrepreneurs Modified Pipeline Date Range Crit
- SubQry
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]
- [SubQry Get Entrepreneurs Modified Pipeline Date Range Crit].[Pipeline ID]
- ProcessStatus.[Step Number]
- [SubQry Get Entrepreneurs Modified Pipeline Date Range Crit].[First Day Step 8]

## Order By

Entrepreneurs.[Entrepreneur ID]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], [SubQry Get Entrepreneurs Modified Pipeline Date Range Crit].[Pipeline ID], ProcessStatus.[Step Number], [SubQry Get Entrepreneurs Modified Pipeline Date Range Crit].[First Day Step 8] FROM [SubQry Get Entrepreneurs Modified Pipeline Date Range Crit], [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus]
```
