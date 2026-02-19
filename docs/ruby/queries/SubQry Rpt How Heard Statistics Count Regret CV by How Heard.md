# Query: SubQry Rpt How Heard Statistics Count Regret CV by How Heard

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Rpt How Heard Statistics Criteria

## Columns Selected

- [SubQry Rpt How Heard Statistics Criteria].[How Heard About Position]
- Count([SubQry Rpt How Heard Statistics Criteria].[Application ID])

## Where Clause

```
((([SubQry Rpt How Heard Statistics Criteria].[Application Status ID])=30 Or ([S
```

## SQL

```sql
SELECT [SubQry Rpt How Heard Statistics Criteria].[How Heard About Position], Count([SubQry Rpt How Heard Statistics Criteria].[Application ID]) FROM [SubQry Rpt How Heard Statistics Criteria] WHERE ((([SubQry Rpt How Heard Statistics Criteria].[Application Status ID])=30 Or ([S
```
