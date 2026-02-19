# Query: SubQry Rpt Count Terminations by Del Loc

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Count Terminations Dist Model Criteria
- SubQry

## Columns Selected

- [SubQry Count Terminations Dist Model Criteria].[Delivery Location ID]
- Count([SubQry Count Terminations Dist Model Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count Terminations Dist Model Criteria].[Delivery Location ID], Count([SubQry Count Terminations Dist Model Criteria].[Entrepreneur Status ID]) FROM [SubQry Count Terminations Dist Model Criteria]
```
