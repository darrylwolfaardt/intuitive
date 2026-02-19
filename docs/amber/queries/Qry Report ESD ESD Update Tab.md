# Query: Qry Report ESD ESD Update Tab

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Sum Total Allocated by Entrepreneur Programme Year
- Entrepreneur
- Qry Get Last Programme Year Pillar by Principal Project
- Entrepreneur Company

## Columns Selected

- [Qry Get Last Programme Year Pillar by Principal Project].[Principal Project Pil
- [Entrepreneur Company].[Entrepreneur Company ID]
- [Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar]
- [Entrepreneur Company].[Company Name]
- [Entrepreneur Company].[Brief Description of Business]
- [Entrepreneur Company].[Percentage Black Owned]
- [Entrepreneur Company].[Percentage Women Black Owned]
- [Business Address 1] & IIf(IsNull([Business Address 2]),\
- [Qry Get Last Programme Year Pillar by Principal Project].[Total Programme Amoun
- IIf(IsNull([Total Allocated]),0,[Total Allocated])
- [Qry Get Last Programme Year Pillar by Principal Project].[Allocated Amount]
- IIf(IsNull([Total Programme Amount]),0,[Total Programme Amount])-IIf(IsNull([Tot
- [Qry Get Last Programme Year Pillar by Principal Project].[Principal Project ID]

## Where Clause

```
((([Qry Get Last Programme Year Pillar by Principal Project].[Principal Project 
```

## Order By

[Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar], [Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Qry Get Last Programme Year Pillar by Principal Project].[Principal Project Pil, [Entrepreneur Company].[Entrepreneur Company ID], [Qry Get Last Programme Year Pillar by Principal Project].[BBBEE Pillar], [Entrepreneur Company].[Company Name], [Entrepreneur Company].[Brief Description of Business], [Entrepreneur Company].[Percentage Black Owned], [Entrepreneur Company].[Percentage Women Black Owned], [Business Address 1] & IIf(IsNull([Business Address 2]),\, [Qry Get Last Programme Year Pillar by Principal Project].[Total Programme Amoun, IIf(IsNull([Total Allocated]),0,[Total Allocated]), [Qry Get Last Programme Year Pillar by Principal Project].[Allocated Amount], IIf(IsNull([Total Programme Amount]),0,[Total Programme Amount])-IIf(IsNull([Tot, [Qry Get Last Programme Year Pillar by Principal Project].[Principal Project ID] FROM [Entrepreneur Company], [Qry Get Last Programme Year Pillar by Principal Project], [Qry Sum Total Allocated by Entrepreneur Programme Year] WHERE ((([Qry Get Last Programme Year Pillar by Principal Project].[Principal Project 
```
