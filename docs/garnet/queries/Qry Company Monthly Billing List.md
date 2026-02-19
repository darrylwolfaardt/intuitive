# Query: Qry Company Monthly Billing List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- Delivery Locations
- Principal Projects
- Entrepreneur Company
- Entrepreneur Company Monthly Billings
- Entrepreneur
- Principals
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Monthly Billings].[Entrepreneur Company Billings ID]
- [Entrepreneur Company Monthly Billings].[Principal Project Pillar ID]
- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company].[Company Name]
- [Delivery Locations].[Delivery Location]
- [Entrepreneur Company Programme Years].[Programme Year]
- [Principal] & \
- [Principal Project Pillars].[BBBEE Pillar]
- [Entrepreneur Company Monthly Billings].[Billing Date]
- [Entrepreneur Company Monthly Billings].[Billing Amount]

## SQL

```sql
SELECT [Entrepreneur Company Monthly Billings].[Entrepreneur Company Billings ID], [Entrepreneur Company Monthly Billings].[Principal Project Pillar ID], [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company].[Company Name], [Delivery Locations].[Delivery Location], [Entrepreneur Company Programme Years].[Programme Year], [Principal] & \, [Principal Project Pillars].[BBBEE Pillar], [Entrepreneur Company Monthly Billings].[Billing Date], [Entrepreneur Company Monthly Billings].[Billing Amount] FROM [Entrepreneur Company Principal Projects], [Entrepreneur Company Programme Years], [Entrepreneur Company], [Delivery Locations], [Principal Project Pillars], [Principal Projects], [Principals], [Entrepreneur Company Monthly Billings]
```
