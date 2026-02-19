# Query: Qry Company Monthly Billing List Temp

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- Temp Entrepreneur Company Monthly Billings
- Delivery Locations
- Principal Projects
- Entrepreneur Company
- Qry Sum Total Billed by Company PP and Project Pillar
- Temp
- Principals
- Entrepreneur Company Principal Projects

## Columns Selected

- [Temp Entrepreneur Company Monthly Billings].[Entrepreneur Company Principal Pro
- [Entrepreneur Company].[Company Name]
- [Delivery Locations].[Delivery Location]
- [Principal] & \
- [Principal Project Pillars].[BBBEE Pillar]
- [Temp Entrepreneur Company Monthly Billings].[Billing Amount]
- Round(IIf(IsNull([Total Billed]),0,[Total Billed]),2)
- Round([Allocated Amount]-Round(IIf(IsNull([Total Billed]),0,[Total Billed]),2),2

## Order By

Round([Allocated Amount]-Round(IIf(IsNull([Total Billed]),0,[Total Billed]),2),2, [Principal] & \

## SQL

```sql
SELECT [Temp Entrepreneur Company Monthly Billings].[Entrepreneur Company Principal Pro, [Entrepreneur Company].[Company Name], [Delivery Locations].[Delivery Location], [Principal] & \, [Principal Project Pillars].[BBBEE Pillar], [Temp Entrepreneur Company Monthly Billings].[Billing Amount], Round(IIf(IsNull([Total Billed]),0,[Total Billed]),2), Round([Allocated Amount]-Round(IIf(IsNull([Total Billed]),0,[Total Billed]),2),2 FROM [Temp Entrepreneur Company Monthly Billings], [Entrepreneur Company Principal Projects], [Entrepreneur Company Programme Years], [Entrepreneur Company], [Delivery Locations], [Principal Project Pillars], [Principal Projects], [Principals], [Qry Sum Total Billed by Company PP and Project Pillar]
```
