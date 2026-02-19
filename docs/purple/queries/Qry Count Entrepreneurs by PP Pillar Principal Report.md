# Query: Qry Count Entrepreneurs by PP Pillar Principal Report

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Entrepreneur Company
- Entrepreneur Company Programme Years
- Entrepreneurs

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Principal Project Pillars].[BBBEE Pillar]
- Count(Entrepreneurs.[Entrepreneur ID])

## Where Clause

```
((([Entrepreneur Company].[Company Status ID])=1 Or ([Entrepreneur Company].[Com
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Principal Project Pillars].[BBBEE Pillar], Count(Entrepreneurs.[Entrepreneur ID]) FROM [Entrepreneurs], [Principal Project Pillars], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company].[Company Status ID])=1 Or ([Entrepreneur Company].[Com
```
