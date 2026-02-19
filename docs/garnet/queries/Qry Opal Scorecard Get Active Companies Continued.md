# Query: Qry Opal Scorecard Get Active Companies Continued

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
- Entrepreneurs.[Division ID]
- Entrepreneurs.[Distribution Model ID]
- [Entrepreneur Company].[Company Delivery Location ID]
- [Entrepreneur Company Status History].[Company Status ID]
- [Entrepreneur Company Status History].[Date Status Changed]

## Where Clause

```
(((Entrepreneurs.[Division ID])=1) AND ((Entrepreneurs.[Distribution Model ID])=
```

## SQL

```sql
SELECT [Entrepreneur Company Status History].[Entrepreneur Company ID], Entrepreneurs.[Division ID], Entrepreneurs.[Distribution Model ID], [Entrepreneur Company].[Company Delivery Location ID], [Entrepreneur Company Status History].[Company Status ID], [Entrepreneur Company Status History].[Date Status Changed] FROM [Entrepreneurs], [Entrepreneur Company], [Entrepreneur Company Status History] WHERE (((Entrepreneurs.[Division ID])=1) AND ((Entrepreneurs.[Distribution Model ID])=
```
