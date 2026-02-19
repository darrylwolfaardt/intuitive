# Query: SubQry Rpt More Than 3 Follow Ups Count

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneur

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur ID]
- Count([Entrepreneur Status History].[Entrepreneur Status ID])

## Where Clause

```
((([Entrepreneur Status History].[Process Status ID])=1) And (([Entrepreneur Sta
```

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur ID], Count([Entrepreneur Status History].[Entrepreneur Status ID]) FROM [Entrepreneur Status History] WHERE ((([Entrepreneur Status History].[Process Status ID])=1) And (([Entrepreneur Sta
```
