# Query: Qry SubRpt Pipeline Process Status by Lead Type

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Process Status by Lead Type Criteria

## Columns Selected

- Count([SubQry Count Process Status by Lead Type Criteria].[Entrepreneur ID])
- Status
- [SubQry Count Process Status by Lead Type Criteria].[Sort Order]

## Where Clause

```
((([SubQry Count Process Status by Lead Type Criteria].[Step Number])>=2 And ([S
```

## SQL

```sql
SELECT Count([SubQry Count Process Status by Lead Type Criteria].[Entrepreneur ID]), [SubQry Count Process Status by Lead Type Criteria].Status, [SubQry Count Process Status by Lead Type Criteria].[Sort Order] FROM [SubQry Count Process Status by Lead Type Criteria] WHERE ((([SubQry Count Process Status by Lead Type Criteria].[Step Number])>=2 And ([S
```
