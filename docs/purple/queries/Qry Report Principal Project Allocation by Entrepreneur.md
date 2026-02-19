# Query: Qry Report Principal Project Allocation by Entrepreneur

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- CompanyStatus
- Principal Projects
- Products
- Entrepreneur Company
- Qry Sum Total Allocated Amt by Company
- Principals
- Principal
- Entrepreneur Company Programme Years
- Entrepreneurs
- Delivery Locations

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Process Status ID]
- [Entrepreneur Company].[Company Status ID]
- [Principal] & \
- Status
- [Entrepreneur Company].[Company Name]
- [Entrepreneur Company Programme Years].[Programme Year]
- [Principal Project Pillars].[BBBEE Pillar]
- [Entrepreneur Company Principal Projects].[Allocated Amount]
- [Qry Sum Total Allocated Amt by Company].[Total Allocated Amt]
- [Entrepreneur Company Programme Years].[Total Programme Amount]
- [Entrepreneur Company Programme Years].[Total Programme Amount]-[Total Allocated
- [First Name] & \

## Where Clause

```
(((Entrepreneurs.[Process Status ID])=91) AND (([Entrepreneur Company].[Company 
```

## Order By

[Principal] & \

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Process Status ID], [Entrepreneur Company].[Company Status ID], [Principal] & \, CompanyStatus.Status, [Entrepreneur Company].[Company Name], [Entrepreneur Company Programme Years].[Programme Year], [Principal Project Pillars].[BBBEE Pillar], [Entrepreneur Company Principal Projects].[Allocated Amount], [Qry Sum Total Allocated Amt by Company].[Total Allocated Amt], [Entrepreneur Company Programme Years].[Total Programme Amount], [Entrepreneur Company Programme Years].[Total Programme Amount]-[Total Allocated, [First Name] & \ FROM [Principal Projects], [Principals], [Entrepreneurs], [Products], [Principal Project Pillars], [Entrepreneur Company], [Delivery Locations], [Qry Sum Total Allocated Amt by Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [CompanyStatus] WHERE (((Entrepreneurs.[Process Status ID])=91) AND (([Entrepreneur Company].[Company 
```
