# Query: Qry Report Active Companies Email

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
- Entrepreneurs.[Process Status ID]
- Entrepreneurs.[Distribution Model ID]
- [Distribution Models].[Distribution Model]
- Entrepreneurs.[Entrepreneur ID]
- [Entrepreneur Company].[Company Name]
- [First Name] & \
- Entrepreneurs.[Email Address]

## Where Clause

```
((([Entrepreneur Company].[Company Status ID])=3) AND ((Entrepreneurs.[Process S
```

## Order By

[Distribution Models].[Distribution Model], [Entrepreneur Company].[Company Name], [First Name] & \

## SQL

```sql
SELECT [Entrepreneur Company].[Company Status ID], Entrepreneurs.[Process Status ID], Entrepreneurs.[Distribution Model ID], [Distribution Models].[Distribution Model], Entrepreneurs.[Entrepreneur ID], [Entrepreneur Company].[Company Name], [First Name] & \, Entrepreneurs.[Email Address] FROM [Entrepreneurs], [Entrepreneur Company], [Distribution Models] WHERE ((([Entrepreneur Company].[Company Status ID])=3) AND ((Entrepreneurs.[Process S
```
