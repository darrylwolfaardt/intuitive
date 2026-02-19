# Query: SubQry Rpt Count Meetings by Del Loc

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Meetings Dist Model Criteria

## Columns Selected

- [SubQry Count Meetings Dist Model Criteria].[Delivery Location ID]
- Count([SubQry Count Meetings Dist Model Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count Meetings Dist Model Criteria].[Delivery Location ID], Count([SubQry Count Meetings Dist Model Criteria].[Entrepreneur Status ID]) FROM [SubQry Count Meetings Dist Model Criteria]
```
