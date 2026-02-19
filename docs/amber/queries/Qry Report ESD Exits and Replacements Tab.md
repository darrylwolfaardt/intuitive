# Query: Qry Report ESD Exits and Replacements Tab

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- NonGraduateReason
- CompanyProgrammeYearStatus
- Entrepreneur
- Entrepreneur Company
- Entrepreneur Company Programme Years
- CompanyStatus
- Products
- Qry Get Last Programme Year Pillar by Principal Project
- Entrepreneur Company Principal Projects
- Qry Sum Total Allocated by Entrepreneur Programme Year

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar]
- [Entrepreneur Company].[Company Name]
- Product
- [Qry Get Last Programme Year Pillar by Principal Project].[Contract Start Date]
- [Qry Get Last Programme Year Pillar by Principal Project].[Date Status Changed]
- DateDiff(\

## Where Clause

```
((([Qry Get Last Programme Year Pillar by Principal Project].[Company Programme 
```

## Order By

[Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar], [Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar], [Entrepreneur Company].[Company Name], Products.Product, [Qry Get Last Programme Year Pillar by Principal Project].[Contract Start Date], [Qry Get Last Programme Year Pillar by Principal Project].[Date Status Changed], DateDiff(\ FROM [Entrepreneur Company], [Qry Get Last Programme Year Pillar by Principal Project], [Products], [NonGraduateReason], [CompanyStatus], [CompanyProgrammeYearStatus], [Entrepreneur Company Principal Projects], [Entrepreneur Company Programme Years], [Entrepreneur Company], [Qry Sum Total Allocated by Entrepreneur Programme Year] WHERE ((([Qry Get Last Programme Year Pillar by Principal Project].[Company Programme 
```
