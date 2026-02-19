# Query: Qry Get Entrepreneurs Modified Pipeline Last 6 Months

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- SubQry Get Entrepreneurs Modified Pipeline Last 6 Months Crit
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- [SubQry Get Entrepreneurs Modified Pipeline Last 6 Months Crit].[Pipeline ID]
- Entrepreneurs.[Date Record Created]
- ProcessStatus.[Step Number]
- [SubQry Get Entrepreneurs Modified Pipeline Last 6 Months Crit].[First Day Step 

## Order By

Entrepreneurs.[Entrepreneur ID]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], [SubQry Get Entrepreneurs Modified Pipeline Last 6 Months Crit].[Pipeline ID], Entrepreneurs.[Date Record Created], ProcessStatus.[Step Number], [SubQry Get Entrepreneurs Modified Pipeline Last 6 Months Crit].[First Day Step  FROM [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus], [SubQry Get Entrepreneurs Modified Pipeline Last 6 Months Crit]
```
