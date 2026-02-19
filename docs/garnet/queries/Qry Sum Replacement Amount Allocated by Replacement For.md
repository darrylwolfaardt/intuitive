# Query: Qry Sum Replacement Amount Allocated by Replacement For

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Principal Projects].[Replacement For]
- Sum([Entrepreneur Company Principal Projects].[Allocated Amount])
- [Entrepreneur Company Principal Projects].[Replacement Status]
- Sum([Entrepreneur Company Principal Projects].[Selection Fee])

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Replacement For], Sum([Entrepreneur Company Principal Projects].[Allocated Amount]), [Entrepreneur Company Principal Projects].[Replacement Status], Sum([Entrepreneur Company Principal Projects].[Selection Fee]) FROM [Entrepreneur Company Principal Projects]
```
