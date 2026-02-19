# Query: Qry Report Raizcorpossible Companies Email

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company
- Entrepreneurs
- Distribution Models

## Columns Selected

- [Entrepreneur Company].[Company Status ID]
- Entrepreneurs.[Distribution Model ID]
- [Distribution Models].[Distribution Model]
- Entrepreneurs.[Entrepreneur ID]
- [Entrepreneur Company].[Company Name]
- [First Name] & \
- Entrepreneurs.[Email Address]

## Where Clause

```
((([Entrepreneur Company].[Company Status ID])=2 Or ([Entrepreneur Company].[Com
```

## Order By

[Distribution Models].[Distribution Model], [Entrepreneur Company].[Company Name], [First Name] & \

## SQL

```sql
SELECT [Entrepreneur Company].[Company Status ID], Entrepreneurs.[Distribution Model ID], [Distribution Models].[Distribution Model], Entrepreneurs.[Entrepreneur ID], [Entrepreneur Company].[Company Name], [First Name] & \, Entrepreneurs.[Email Address] FROM [Entrepreneurs], [Entrepreneur Company], [Distribution Models] WHERE ((([Entrepreneur Company].[Company Status ID])=2 Or ([Entrepreneur Company].[Com
```
