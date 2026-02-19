# Query: JB Qry Reverse Sept Monthly Billings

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
- [Entrepreneur Company Monthly Billings].[Billing Date]
- [Entrepreneur Company Monthly Billings].[Billing Amount]
- [Principal] & \
- [Entrepreneur Company].[Company Name]
- [Entrepreneur Company Programme Years].[Ignition Date]
- [Entrepreneur Company Programme Years].[Company Programme Year Status ID]
- [Entrepreneur Company Programme Years].[Date Status Changed]

## Where Clause

```
((([Entrepreneur Company Monthly Billings].[Billing Date])=#9/30/2022#) AND (([E
```

## Order By

[Principal] & \, [Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Entrepreneur Company Monthly Billings].[Entrepreneur Company Billings ID], [Entrepreneur Company Monthly Billings].[Billing Date], [Entrepreneur Company Monthly Billings].[Billing Amount], [Principal] & \, [Entrepreneur Company].[Company Name], [Entrepreneur Company Programme Years].[Ignition Date], [Entrepreneur Company Programme Years].[Company Programme Year Status ID], [Entrepreneur Company Programme Years].[Date Status Changed] FROM [Entrepreneur Company Monthly Billings], [Entrepreneur Company Principal Projects], [Entrepreneur Company Programme Years], [Entrepreneur Company], [Principal Project Pillars], [Principal Projects], [Principals] WHERE ((([Entrepreneur Company Monthly Billings].[Billing Date])=#9/30/2022#) AND (([E
```
