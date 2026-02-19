# Query: Qry Assigned Companies with No Submissions

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Submissions
- Entrepreneur
- Entrepreneurs
- Entrepreneur Company

## Columns Selected

- [Entrepreneur Company].[RC Bookkeeper Assigned]
- Entrepreneurs.[Process Status ID]
- [Entrepreneur Company].[Company Name]
- Submissions.[Entrepreneur Company ID]

## Where Clause

```
((([Entrepreneur Company].[RC Bookkeeper Assigned]) Is Not Null) AND ((Entrepren
```

## Order By

[Entrepreneur Company].[RC Bookkeeper Assigned], [Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Entrepreneur Company].[RC Bookkeeper Assigned], Entrepreneurs.[Process Status ID], [Entrepreneur Company].[Company Name], Submissions.[Entrepreneur Company ID] FROM [Entrepreneur Company], [Entrepreneurs], [Submissions] WHERE ((([Entrepreneur Company].[RC Bookkeeper Assigned]) Is Not Null) AND ((Entrepren
```
