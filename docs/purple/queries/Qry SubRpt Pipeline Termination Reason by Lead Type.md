# Query: Qry SubRpt Pipeline Termination Reason by Lead Type

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Count Process Status by Lead Type Criteria

## Columns Selected

- Count([SubQry Count Process Status by Lead Type Criteria].[Entrepreneur ID])
- [SubQry Count Process Status by Lead Type Criteria].[Process Status ID]
- [SubQry Count Process Status by Lead Type Criteria].[Termination Reason]

## SQL

```sql
SELECT Count([SubQry Count Process Status by Lead Type Criteria].[Entrepreneur ID]), [SubQry Count Process Status by Lead Type Criteria].[Process Status ID], [SubQry Count Process Status by Lead Type Criteria].[Termination Reason] FROM [SubQry Count Process Status by Lead Type Criteria]
```
