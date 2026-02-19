# Query: SubQry Rpt Count Terminations by Owned By

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Count Terminations Criteria
- SubQry

## Columns Selected

- OwnedBy
- Count([SubQry Count Terminations Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count Terminations Criteria].OwnedBy, Count([SubQry Count Terminations Criteria].[Entrepreneur Status ID]) FROM [SubQry Count Terminations Criteria]
```
