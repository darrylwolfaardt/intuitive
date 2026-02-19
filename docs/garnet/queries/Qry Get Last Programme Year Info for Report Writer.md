# Query: Qry Get Last Programme Year Info for Report Writer

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- Entrepreneurs
- CompanyProgrammeYearStatus
- Principal Projects
- Entrepreneur Company
- Qry Sum Total Allocated Amt by Company
- Qry Get Last Programme Year ID by Company
- Principals
- Entrepreneur Company Principal Projects
- Products

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- Entrepreneurs.[Division ID]
- [Entrepreneur Company Programme Years].[Programme Year]
- [Entrepreneur Company Programme Years].[Company Programme Year Status ID]
- CompanyProgrammeYearStatus.[Programme Year Status]
- [Principal Project Pillars].[Principal Project ID]
- [Principal] & \
- Principal
- [Entrepreneur Company Principal Projects].[Selection Fee]
- [Entrepreneur Company Programme Years].[Product ID]
- Product
- [Entrepreneur Company Programme Years].[Contract Start Date]

## Order By

[Entrepreneur Company].[Entrepreneur Company ID]

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], Entrepreneurs.[Division ID], [Entrepreneur Company Programme Years].[Programme Year], [Entrepreneur Company Programme Years].[Company Programme Year Status ID], CompanyProgrammeYearStatus.[Programme Year Status], [Principal Project Pillars].[Principal Project ID], [Principal] & \, Principals.Principal, [Entrepreneur Company Principal Projects].[Selection Fee], [Entrepreneur Company Programme Years].[Product ID], Products.Product, [Entrepreneur Company Programme Years].[Contract Start Date] FROM [Products], [Entrepreneur Company Programme Years], [Qry Sum Total Allocated Amt by Company], [Entrepreneur Company], [Entrepreneurs], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Principal Projects], [Principals], [CompanyProgrammeYearStatus], [Qry Get Last Programme Year ID by Company]
```
