# Query: Qry Count Entreprenur Steps Total at 8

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
((([Temp Entrepreneur Steps].[Step 8 Last Date]) Is Not Null))
```

## SQL

```sql
SELECT [Temp Entrepreneur Steps].OwnedBy, Count([Temp Entrepreneur Steps].[Record ID]) FROM [Temp Entrepreneur Steps] WHERE ((([Temp Entrepreneur Steps].[Step 8 Last Date]) Is Not Null))
```
