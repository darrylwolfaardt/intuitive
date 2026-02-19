# Query: Qry SubRpt Lead Delivery Location by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Process Status by Principal Project Criteria

## Columns Selected

- Count([SubQry Count Process Status by Principal Project Criteria].[Entrepreneur 
- [SubQry Count Process Status by Principal Project Criteria].[Process Status ID]
- [SubQry Count Process Status by Principal Project Criteria].[Delivery Location]

## SQL

```sql
SELECT Count([SubQry Count Process Status by Principal Project Criteria].[Entrepreneur , [SubQry Count Process Status by Principal Project Criteria].[Process Status ID], [SubQry Count Process Status by Principal Project Criteria].[Delivery Location] FROM [SubQry Count Process Status by Principal Project Criteria]
```
