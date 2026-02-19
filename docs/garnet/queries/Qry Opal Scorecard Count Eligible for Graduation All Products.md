# Query: Qry Opal Scorecard Count Eligible for Graduation All Products

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Opal Scorecard Source

## Columns Selected

- Count([SubQry Opal Scorecard Source].[Entrepreneur Company ID])

## Where Clause

```
((([SubQry Opal Scorecard Source].[Eligible for Graduating])=\"yes\"))
```

## SQL

```sql
SELECT Count([SubQry Opal Scorecard Source].[Entrepreneur Company ID]) FROM [SubQry Opal Scorecard Source] WHERE ((([SubQry Opal Scorecard Source].[Eligible for Graduating])=\"yes\"))
```
