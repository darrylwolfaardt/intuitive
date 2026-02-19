# Query: Qry Sum Total Allocated by Entrepreneur Programme Year

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Principal Projects].[Entrepreneur Company Programme Years 
- Sum([Entrepreneur Company Principal Projects].[Allocated Amount])

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Entrepreneur Company Programme Years , Sum([Entrepreneur Company Principal Projects].[Allocated Amount]) FROM [Entrepreneur Company Principal Projects]
```
