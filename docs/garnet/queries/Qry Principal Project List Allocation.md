# Query: Qry Principal Project List Allocation

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- CompanyProgrammeYearStatus
- Principal Projects
- Qry Sum Total Allocated Amt by Company
- Entrepreneur
- ProgrammeYearLookup
- Principals
- Entrepreneur Company Principal Projects
- Products

## Columns Selected

- [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID]
- [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec
- [Entrepreneur Company Programme Years].[Company Programme Year Status ID]
- [Entrepreneur Company Programme Years].[Entrepreneur Company ID]
- [Entrepreneur Company Programme Years].[Programme Year]
- Product
- Products.[Programme Year Length]
- [Entrepreneur Company Programme Years].[Ignition Date]
- [Principal] & \
- [Entrepreneur Company Principal Projects].[Allocated Amount]
- CompanyProgrammeYearStatus.[Programme Year Status]
- [Entrepreneur Company Programme Years].[Total Programme Amount]
- [Qry Sum Total Allocated Amt by Company].[Total Allocated Amt]
- [Total Programme Amount]-[Total Allocated Amt]
- [Total Selection Fee]-[Total Selection Amt]

## Order By

[Entrepreneur Company Programme Years].[Entrepreneur Company ID], [Entrepreneur Company Programme Years].[Programme Year], [Entrepreneur Company Programme Years].[Ignition Date], [Principal] & \

## SQL

```sql
SELECT [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID], [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec, [Entrepreneur Company Programme Years].[Company Programme Year Status ID], [Entrepreneur Company Programme Years].[Entrepreneur Company ID], [Entrepreneur Company Programme Years].[Programme Year], Products.Product, Products.[Programme Year Length], [Entrepreneur Company Programme Years].[Ignition Date], [Principal] & \, [Entrepreneur Company Principal Projects].[Allocated Amount], CompanyProgrammeYearStatus.[Programme Year Status], [Entrepreneur Company Programme Years].[Total Programme Amount], [Qry Sum Total Allocated Amt by Company].[Total Allocated Amt], [Total Programme Amount]-[Total Allocated Amt], [Total Selection Fee]-[Total Selection Amt] FROM [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Principal Projects], [Principals], [CompanyProgrammeYearStatus], [Products], [ProgrammeYearLookup], [Qry Sum Total Allocated Amt by Company]
```
