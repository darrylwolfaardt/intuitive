# Query: Qry Principal Project List Main Dashboard

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- ProgrammeYearLookup
- Entrepreneur
- Entrepreneur Company Programme Years
- CompanyProgrammeYearStatus
- Principal Projects
- Principal Project Pillars
- Principals
- Products
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID]
- [Entrepreneur Company Programme Years].[Entrepreneur Company ID]
- [Entrepreneur Company Programme Years].[Programme Year]
- Product
- [Entrepreneur Company Programme Years].[Ignition Date]
- [Principal] & \
- [Entrepreneur Company Principal Projects].[Allocated Amount]
- CompanyProgrammeYearStatus.[Programme Year Status]
- ProgrammeYearLookup.[Sort Order]

## Order By

[Entrepreneur Company Programme Years].[Ignition Date], [Principal] & \

## SQL

```sql
SELECT [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID], [Entrepreneur Company Programme Years].[Entrepreneur Company ID], [Entrepreneur Company Programme Years].[Programme Year], Products.Product, [Entrepreneur Company Programme Years].[Ignition Date], [Principal] & \, [Entrepreneur Company Principal Projects].[Allocated Amount], CompanyProgrammeYearStatus.[Programme Year Status], ProgrammeYearLookup.[Sort Order] FROM [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Principal Projects], [Principals], [CompanyProgrammeYearStatus], [Products], [ProgrammeYearLookup]
```
