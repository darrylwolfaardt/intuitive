# Query: Qry SubRpt Lead Process Status by Delivery Location

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Process Status by Delivery Location Criteria

## Columns Selected

- Count([SubQry Count Process Status by Delivery Location Criteria].[Entrepreneur 
- [SubQry Count Process Status by Delivery Location Criteria].[Step Number]
- Status
- [SubQry Count Process Status by Delivery Location Criteria].[Sort Order]

## SQL

```sql
SELECT Count([SubQry Count Process Status by Delivery Location Criteria].[Entrepreneur , [SubQry Count Process Status by Delivery Location Criteria].[Step Number], [SubQry Count Process Status by Delivery Location Criteria].Status, [SubQry Count Process Status by Delivery Location Criteria].[Sort Order] FROM [SubQry Count Process Status by Delivery Location Criteria]
```
