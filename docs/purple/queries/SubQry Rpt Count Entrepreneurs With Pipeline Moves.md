# Query: SubQry Rpt Count Entrepreneurs With Pipeline Moves

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count EPs With Pipeline Moves Criteria

## Columns Selected

- OwnedBy
- Count([SubQry Count EPs With Pipeline Moves Criteria].[Entrepreneur ID])

## SQL

```sql
SELECT [SubQry Count EPs With Pipeline Moves Criteria].OwnedBy, Count([SubQry Count EPs With Pipeline Moves Criteria].[Entrepreneur ID]) FROM [SubQry Count EPs With Pipeline Moves Criteria]
```
