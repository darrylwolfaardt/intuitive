# Query: Qry Count Entreprenur Steps Total at 1 and 7

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Temp Entrepreneur Steps
- Temp

## Columns Selected

- OwnedBy
- Count([Temp Entrepreneur Steps].[Record ID])

## Where Clause

```
((([Temp Entrepreneur Steps].[Step 1 Last Date]) Is Not Null) AND (([Temp Entrep
```

## SQL

```sql
SELECT [Temp Entrepreneur Steps].OwnedBy, Count([Temp Entrepreneur Steps].[Record ID]) FROM [Temp Entrepreneur Steps] WHERE ((([Temp Entrepreneur Steps].[Step 1 Last Date]) Is Not Null) AND (([Temp Entrep
```
