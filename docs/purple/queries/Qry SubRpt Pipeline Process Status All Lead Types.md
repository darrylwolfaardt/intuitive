# Query: Qry SubRpt Pipeline Process Status All Lead Types

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Process Status All Lead Types Criteria

## Columns Selected

- Count([SubQry Count Process Status All Lead Types Criteria].[Entrepreneur ID])
- Status
- [SubQry Count Process Status All Lead Types Criteria].[Sort Order]

## Where Clause

```
((([SubQry Count Process Status All Lead Types Criteria].[Step Number])>=2 And (
```

## SQL

```sql
SELECT Count([SubQry Count Process Status All Lead Types Criteria].[Entrepreneur ID]), [SubQry Count Process Status All Lead Types Criteria].Status, [SubQry Count Process Status All Lead Types Criteria].[Sort Order] FROM [SubQry Count Process Status All Lead Types Criteria] WHERE ((([SubQry Count Process Status All Lead Types Criteria].[Step Number])>=2 And (
```
