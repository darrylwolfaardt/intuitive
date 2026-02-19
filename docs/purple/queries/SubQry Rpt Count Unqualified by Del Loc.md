# Query: SubQry Rpt Count Unqualified by Del Loc

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Count Unqualified Dist Model Criteria
- SubQry

## Columns Selected

- [SubQry Count Unqualified Dist Model Criteria].[Delivery Location ID]
- Count([SubQry Count Unqualified Dist Model Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count Unqualified Dist Model Criteria].[Delivery Location ID], Count([SubQry Count Unqualified Dist Model Criteria].[Entrepreneur Status ID]) FROM [SubQry Count Unqualified Dist Model Criteria]
```
