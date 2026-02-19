# Query: Qry Count Exited Companies by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Entrepreneur Company
- Entrepreneur
- Entrepreneur Company Programme Years

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- Count([Entrepreneur Company].[Entrepreneur Company ID])

## Where Clause

```
((([Entrepreneur Company Programme Years].[Company Programme Year Status ID])=2 
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], Count([Entrepreneur Company].[Entrepreneur Company ID]) FROM [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars] WHERE ((([Entrepreneur Company Programme Years].[Company Programme Year Status ID])=2 
```
