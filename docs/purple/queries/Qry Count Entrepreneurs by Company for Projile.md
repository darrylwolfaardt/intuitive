# Query: Qry Count Entrepreneurs by Company for Projile

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company
- Entrepreneurs

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- Count(Entrepreneurs.[Entrepreneur ID])

## Where Clause

```
((([Entrepreneur Company].[Company Status ID])=1 Or ([Entrepreneur Company].[Com
```

## Order By

Count(Entrepreneurs.[Entrepreneur ID])

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], Count(Entrepreneurs.[Entrepreneur ID]) FROM [Entrepreneur Company], [Entrepreneurs] WHERE ((([Entrepreneur Company].[Company Status ID])=1 Or ([Entrepreneur Company].[Com
```
