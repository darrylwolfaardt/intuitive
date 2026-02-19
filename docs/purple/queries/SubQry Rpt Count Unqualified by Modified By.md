# Query: SubQry Rpt Count Unqualified by Modified By

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Unqualified Criteria

## Columns Selected

- [SubQry Count Unqualified Criteria].[Delivery Location]
- [SubQry Count Unqualified Criteria].[Status Modified By]
- Count([SubQry Count Unqualified Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count Unqualified Criteria].[Delivery Location], [SubQry Count Unqualified Criteria].[Status Modified By], Count([SubQry Count Unqualified Criteria].[Entrepreneur Status ID]) FROM [SubQry Count Unqualified Criteria]
```
