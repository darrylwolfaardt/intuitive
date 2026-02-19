# Query: Qry Sum Total Allocated Amt by Company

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
- Sum([Entrepreneur Company Principal Projects].[Selection Fee])

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Entrepreneur Company Programme Years , Sum([Entrepreneur Company Principal Projects].[Allocated Amount]), Sum([Entrepreneur Company Principal Projects].[Selection Fee]) FROM [Entrepreneur Company Principal Projects]
```
