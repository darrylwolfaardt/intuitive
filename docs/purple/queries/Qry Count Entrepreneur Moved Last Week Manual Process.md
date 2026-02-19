# Query: Qry Count Entrepreneur Moved Last Week Manual Process

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Get Entrepreneur Moved Last Week
- SubQry

## Columns Selected

- Count([SubQry Get Entrepreneur Moved Last Week].[Entrepreneur ID])

## Where Clause

```
((([SubQry Get Entrepreneur Moved Last Week].[Selection Type])=1))
```

## SQL

```sql
SELECT Count([SubQry Get Entrepreneur Moved Last Week].[Entrepreneur ID]) FROM [SubQry Get Entrepreneur Moved Last Week] WHERE ((([SubQry Get Entrepreneur Moved Last Week].[Selection Type])=1))
```
