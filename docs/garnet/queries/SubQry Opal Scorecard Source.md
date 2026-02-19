# Query: SubQry Opal Scorecard Source

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- NonGraduateReason
- Delivery Locations
- CompanyProgrammeYearStatus
- Entrepreneur Company
- Temp
- CompanyStatus
- Temp Entrepreneur Companies for Opal Scorecard
- Products

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company].[Company Name]
- IIf([Delivery Location]=\
- Status
- [Entrepreneur Company].[Company Status ID]
- [Entrepreneur Company].[Date Status Changed]
- Status
- [Temp Entrepreneur Companies for Opal Scorecard].[Date Status Changed During Ran
- IIf(([Entrepreneur Company].[Date Status Changed]>=[Forms]![Frm Opal Scorecard R

## Order By

[Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company].[Company Name], IIf([Delivery Location]=\, CompanyStatus.Status, [Entrepreneur Company].[Company Status ID], [Entrepreneur Company].[Date Status Changed], CompanyStatus_1.Status, [Temp Entrepreneur Companies for Opal Scorecard].[Date Status Changed During Ran, IIf(([Entrepreneur Company].[Date Status Changed]>=[Forms]![Frm Opal Scorecard R FROM [Temp Entrepreneur Companies for Opal Scorecard], [Entrepreneur Company], [CompanyStatus], [CompanyStatus], [Delivery Locations], [Entrepreneur Company Programme Years], [CompanyProgrammeYearStatus], [NonGraduateReason], [Products]
```
