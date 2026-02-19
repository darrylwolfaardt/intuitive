# Query: SubQry Rpt Count Unqualified by Owned By

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Unqualified Criteria

## Columns Selected

- OwnedBy
- Count([SubQry Count Unqualified Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count Unqualified Criteria].OwnedBy, Count([SubQry Count Unqualified Criteria].[Entrepreneur Status ID]) FROM [SubQry Count Unqualified Criteria]
```
