# Query: Qry Report ESD Futures Tab

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs
- Entrepreneur
- Qry Get Last Programme Year Pillar by Principal Project
- Entrepreneur Company

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company].[Company Name]
- [Qry Get Last Programme Year Pillar by Principal Project].[Entrepreneur Company 
- Entrepreneurs.[Recommended Principal Project ID]

## Where Clause

```
((([Qry Get Last Programme Year Pillar by Principal Project].[Entrepreneur Compa
```

## Order By

[Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company].[Company Name], [Qry Get Last Programme Year Pillar by Principal Project].[Entrepreneur Company , Entrepreneurs.[Recommended Principal Project ID] FROM [Entrepreneur Company], [Qry Get Last Programme Year Pillar by Principal Project], [Entrepreneurs] WHERE ((([Qry Get Last Programme Year Pillar by Principal Project].[Entrepreneur Compa
```
