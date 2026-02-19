# Query: Qry Count Current Active Allocated Companies On Pgm by Prin Proj

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Entrepreneur Company
- Principal
- Entrepreneur Company Programme Years

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- Count([Entrepreneur Company].[Entrepreneur Company ID])

## Where Clause

```
((([Entrepreneur Company].[Company Status ID])=3) AND (([Entrepreneur Company Pr
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], Count([Entrepreneur Company].[Entrepreneur Company ID]) FROM [Principal Project Pillars], [Entrepreneur Company Principal Projects], [Entrepreneur Company Programme Years], [Entrepreneur Company] WHERE ((([Entrepreneur Company].[Company Status ID])=3) AND (([Entrepreneur Company Pr
```
