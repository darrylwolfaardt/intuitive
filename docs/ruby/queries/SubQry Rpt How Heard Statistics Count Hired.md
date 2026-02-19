# Query: SubQry Rpt How Heard Statistics Count Hired

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Rpt How Heard Statistics Criteria

## Columns Selected

- Count([SubQry Rpt How Heard Statistics Criteria].[Application ID])

## Where Clause

```
((([SubQry Rpt How Heard Statistics Criteria].[Application Status ID])=27))
```

## SQL

```sql
SELECT Count([SubQry Rpt How Heard Statistics Criteria].[Application ID]) FROM [SubQry Rpt How Heard Statistics Criteria] WHERE ((([SubQry Rpt How Heard Statistics Criteria].[Application Status ID])=27))
```
