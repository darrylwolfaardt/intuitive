# Query: SubQry Rpt Count Meetings by Owned By

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Count Meetings Criteria
- SubQry

## Columns Selected

- OwnedBy
- Count([SubQry Count Meetings Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count Meetings Criteria].OwnedBy, Count([SubQry Count Meetings Criteria].[Entrepreneur Status ID]) FROM [SubQry Count Meetings Criteria]
```
