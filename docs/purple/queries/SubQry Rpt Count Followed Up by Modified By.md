# Query: SubQry Rpt Count Followed Up by Modified By

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Followed Up Criteria

## Columns Selected

- [SubQry Count Followed Up Criteria].[Delivery Location]
- [SubQry Count Followed Up Criteria].[Status Modified By]
- Count([SubQry Count Followed Up Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count Followed Up Criteria].[Delivery Location], [SubQry Count Followed Up Criteria].[Status Modified By], Count([SubQry Count Followed Up Criteria].[Entrepreneur Status ID]) FROM [SubQry Count Followed Up Criteria]
```
