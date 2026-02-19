# Query: Qry SubRpt Lead Process Status by Lead Type

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Process Status by Lead Type Criteria

## Columns Selected

- Count([SubQry Count Process Status by Lead Type Criteria].[Entrepreneur ID])
- [SubQry Count Process Status by Lead Type Criteria].[Step Number]
- Status
- [SubQry Count Process Status by Lead Type Criteria].[Sort Order]

## SQL

```sql
SELECT Count([SubQry Count Process Status by Lead Type Criteria].[Entrepreneur ID]), [SubQry Count Process Status by Lead Type Criteria].[Step Number], [SubQry Count Process Status by Lead Type Criteria].Status, [SubQry Count Process Status by Lead Type Criteria].[Sort Order] FROM [SubQry Count Process Status by Lead Type Criteria]
```
