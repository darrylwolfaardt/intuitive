# Query: JB Issue with Monthly Billings

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- Principal Projects
- Entrepreneur Company
- Entrepreneur Company Monthly Billings
- Entrepreneur
- Principals
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Monthly Billings].[Entrepreneur Company Billings ID]
- [Entrepreneur Company Monthly Billings].[Principal Project Pillar ID]
- [Entrepreneur Company Monthly Billings].[Billing Date]
- [Entrepreneur Company Monthly Billings].[Billing Amount]
- [Entrepreneur Company].[Company Name]
- [Entrepreneur Company Programme Years].[Programme Year]
- [Entrepreneur Company Monthly Billings].[Entrepreneur Company Principal Project 
- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- [Entrepreneur Company Principal Projects].[Date Allocation Created]
- [Principal Project Pillars_1].[BBBEE Pillar]
- [Principal Projects].[Project Name]
- Principal

## Where Clause

```
((([Principal Project Pillars].[Principal Project Pillar ID]) Is Null))
```

## Order By

[Entrepreneur Company Monthly Billings].[Principal Project Pillar ID], [Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Entrepreneur Company Monthly Billings].[Entrepreneur Company Billings ID], [Entrepreneur Company Monthly Billings].[Principal Project Pillar ID], [Entrepreneur Company Monthly Billings].[Billing Date], [Entrepreneur Company Monthly Billings].[Billing Amount], [Entrepreneur Company].[Company Name], [Entrepreneur Company Programme Years].[Programme Year], [Entrepreneur Company Monthly Billings].[Entrepreneur Company Principal Project , [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], [Entrepreneur Company Principal Projects].[Date Allocation Created], [Principal Project Pillars_1].[BBBEE Pillar], [Principal Projects].[Project Name], Principals.Principal FROM [Entrepreneur Company Monthly Billings], [Principal Project Pillars], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Principal Projects], [Principals], [Entrepreneur Company Programme Years], [Entrepreneur Company] WHERE ((([Principal Project Pillars].[Principal Project Pillar ID]) Is Null))
```
