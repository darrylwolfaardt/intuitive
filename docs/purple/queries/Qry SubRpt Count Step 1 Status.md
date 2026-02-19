# Query: Qry SubRpt Count Step 1 Status

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Step 1 Status Criteria

## Columns Selected

- Status
- Count([SubQry Count Step 1 Status Criteria].[Entrepreneur ID])

## SQL

```sql
SELECT [SubQry Count Step 1 Status Criteria].Status, Count([SubQry Count Step 1 Status Criteria].[Entrepreneur ID]) FROM [SubQry Count Step 1 Status Criteria]
```
