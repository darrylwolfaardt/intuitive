# Query: Qry Count Current Blank Year Entrepreneurs by Principal Project

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- Entrepreneurs
- Entrepreneur Company
- Entrepreneur Company Principal Projects

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- Count(Entrepreneurs.[Entrepreneur ID])

## Where Clause

```
((([Entrepreneur Company].[Company Status ID])<>2 And ([Entrepreneur Company].[C
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], Count(Entrepreneurs.[Entrepreneur ID]) FROM [Entrepreneurs], [Principal Project Pillars], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company].[Company Status ID])<>2 And ([Entrepreneur Company].[C
```
