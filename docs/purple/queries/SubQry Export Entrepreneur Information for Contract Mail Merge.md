# Query: SubQry Export Entrepreneur Information for Contract Mail Merge

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- BBBEEPillarLookup
- Entrepreneur Company Principal Projects
- Principal Projects
- Products
- Entrepreneur Company
- Principals
- Entrepreneur Company Programme Years
- Entrepreneurs
- Delivery Locations

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec
- [Project Name] & \
- [Entrepreneur Company Principal Projects].[Allocated Amount]
- [Entrepreneur Company Principal Projects].[Contract Printed]
- [Entrepreneur Company Programme Years].[Contract Start Date]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec, [Project Name] & \, [Entrepreneur Company Principal Projects].[Allocated Amount], [Entrepreneur Company Principal Projects].[Contract Printed], [Entrepreneur Company Programme Years].[Contract Start Date] FROM [Entrepreneurs], [Entrepreneur Company], [Principal Project Pillars], [Principal Projects], [Principals], [Products], [BBBEEPillarLookup], [Delivery Locations], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects]
```
