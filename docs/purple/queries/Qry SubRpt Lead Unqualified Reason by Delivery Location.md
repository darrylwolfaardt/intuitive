# Query: Qry SubRpt Lead Unqualified Reason by Delivery Location

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Process Status by Delivery Location Criteria

## Columns Selected

- Count([SubQry Count Process Status by Delivery Location Criteria].[Entrepreneur 
- [SubQry Count Process Status by Delivery Location Criteria].[Process Status ID]
- [SubQry Count Process Status by Delivery Location Criteria].[Unqualified Reason]

## SQL

```sql
SELECT Count([SubQry Count Process Status by Delivery Location Criteria].[Entrepreneur , [SubQry Count Process Status by Delivery Location Criteria].[Process Status ID], [SubQry Count Process Status by Delivery Location Criteria].[Unqualified Reason] FROM [SubQry Count Process Status by Delivery Location Criteria]
```
