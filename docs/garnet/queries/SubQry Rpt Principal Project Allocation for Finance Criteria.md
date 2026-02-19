# Query: SubQry Rpt Principal Project Allocation for Finance Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal
- Principal Project Pillars
- Delivery Locations
- Principal Projects
- Entrepreneur Company
- Principals
- Entrepreneur Company Principal Projects
- Products

## Columns Selected

- [Entrepreneur Company Principal Projects].[Lump Sum Allocation]
- [Entrepreneur Company].[Company Status ID]
- [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec
- [Entrepreneur Company].[Date Status Changed]
- [Entrepreneur Company Programme Years].[Company Programme Year Status ID]
- IIf([Company Programme Year Status ID]=8,IIf(IsNull([Replacement Status]),\
- IIf([Ring Fencing]=True,\
- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- [Principal Projects].[Principal Project ID]
- [Delivery Locations].[Delivery Location]
- [Entrepreneur Company Programme Years].[Ignition Date]
- [Entrepreneur Company Programme Years].[Contract Start Date]

## Order By

[Principal] & \, [Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Lump Sum Allocation], [Entrepreneur Company].[Company Status ID], [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec, [Entrepreneur Company].[Date Status Changed], [Entrepreneur Company Programme Years].[Company Programme Year Status ID], IIf([Company Programme Year Status ID]=8,IIf(IsNull([Replacement Status]),\, IIf([Ring Fencing]=True,\, [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], [Principal Projects].[Principal Project ID], [Delivery Locations].[Delivery Location], [Entrepreneur Company Programme Years].[Ignition Date], [Entrepreneur Company Programme Years].[Contract Start Date] FROM [Principal Projects], [Principals], [Products], [Principal Project Pillars], [Entrepreneur Company], [Delivery Locations], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects]
```
