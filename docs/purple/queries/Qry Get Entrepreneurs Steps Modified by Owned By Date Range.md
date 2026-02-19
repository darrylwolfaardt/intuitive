# Query: Qry Get Entrepreneurs Steps Modified by Owned By Date Range

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- SubQry
- SubQry Get Entrepreneurs Mod OwnedBy Date Range Crit
- ProcessStatus
- Entrepreneurs

## Columns Selected

- [SubQry Get Entrepreneurs Mod OwnedBy Date Range Crit].[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]
- OwnedBy
- ProcessStatus.[Step Number]
- Max([Entrepreneur Status History].[Date Status Changed])

## SQL

```sql
SELECT [SubQry Get Entrepreneurs Mod OwnedBy Date Range Crit].[Entrepreneur ID], Entrepreneurs.[Date Record Created], Entrepreneurs.OwnedBy, ProcessStatus.[Step Number], Max([Entrepreneur Status History].[Date Status Changed]) FROM [SubQry Get Entrepreneurs Mod OwnedBy Date Range Crit], [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus]
```
