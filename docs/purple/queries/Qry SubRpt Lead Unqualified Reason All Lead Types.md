# Query: Qry SubRpt Lead Unqualified Reason All Lead Types

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Process Status All Lead Types Criteria

## Columns Selected

- Count([SubQry Count Process Status All Lead Types Criteria].[Entrepreneur ID])
- [SubQry Count Process Status All Lead Types Criteria].[Process Status ID]
- [SubQry Count Process Status All Lead Types Criteria].[Unqualified Reason]

## SQL

```sql
SELECT Count([SubQry Count Process Status All Lead Types Criteria].[Entrepreneur ID]), [SubQry Count Process Status All Lead Types Criteria].[Process Status ID], [SubQry Count Process Status All Lead Types Criteria].[Unqualified Reason] FROM [SubQry Count Process Status All Lead Types Criteria]
```
