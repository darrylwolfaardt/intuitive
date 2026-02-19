# Query: Qry Report ESD Graduation Likelyhood Tab

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- NonGraduateReason
- CompanyProgrammeYearStatus
- Entrepreneur
- Entrepreneur Company
- CompanyStatus
- Products
- Qry Get Last Programme Year Pillar by Principal Project
- Qry Sum Total Allocated by Entrepreneur Programme Year

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar]
- [Entrepreneur Company].[Company Name]
- Product
- [Qry Get Last Programme Year Pillar by Principal Project].[Programme Year]

## Where Clause

```
((([Qry Get Last Programme Year Pillar by Principal Project].[Principal Project 
```

## Order By

[Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar], [Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar], [Entrepreneur Company].[Company Name], Products.Product, [Qry Get Last Programme Year Pillar by Principal Project].[Programme Year] FROM [Entrepreneur Company], [Qry Get Last Programme Year Pillar by Principal Project], [Products], [NonGraduateReason], [CompanyStatus], [CompanyProgrammeYearStatus], [Qry Sum Total Allocated by Entrepreneur Programme Year] WHERE ((([Qry Get Last Programme Year Pillar by Principal Project].[Principal Project 
```
