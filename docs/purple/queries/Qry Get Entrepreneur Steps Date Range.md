# Query: Qry Get Entrepreneur Steps Date Range

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- SubQry Get Entrepreneur Steps Date Range Criteria
- SubQry
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Pipeline ID]
- ProcessStatus.[Step Number]
- Max([Entrepreneur Status History].[Date Status Changed])

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Pipeline ID], ProcessStatus.[Step Number], Max([Entrepreneur Status History].[Date Status Changed]) FROM [SubQry Get Entrepreneur Steps Date Range Criteria], [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus]
```
