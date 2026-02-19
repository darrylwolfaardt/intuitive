# Query: Qry Opal Scorecard Get Active Companies New

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs
- Entrepreneur Company Status History
- Entrepreneur Company

## Columns Selected

- [Entrepreneur Company Status History].[Entrepreneur Company ID]
- [Entrepreneur Company Status History].[Company Status ID]
- Entrepreneurs.[Division ID]
- Entrepreneurs.[Distribution Model ID]
- [Entrepreneur Company].[Company Delivery Location ID]
- [Entrepreneur Company Status History].[Date Status Changed]

## Where Clause

```
((([Entrepreneur Company Status History].[Company Status ID])=3) AND ((Entrepren
```

## SQL

```sql
SELECT [Entrepreneur Company Status History].[Entrepreneur Company ID], [Entrepreneur Company Status History].[Company Status ID], Entrepreneurs.[Division ID], Entrepreneurs.[Distribution Model ID], [Entrepreneur Company].[Company Delivery Location ID], [Entrepreneur Company Status History].[Date Status Changed] FROM [Entrepreneurs], [Entrepreneur Company], [Entrepreneur Company Status History] WHERE ((([Entrepreneur Company Status History].[Company Status ID])=3) AND ((Entrepren
```
