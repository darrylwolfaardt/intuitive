# Query: Qry Report Entrepreneur List Principal Projects

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Lead Types
- Principal Projects
- Products
- Entrepreneur Company
- Principals
- IndustryLookup
- ProcessStatus
- Entrepreneur Company Programme Years
- Entrepreneurs
- Delivery Locations

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- [First Name] & \
- [Entrepreneur Company].[Company Status ID]
- [Entrepreneur Company].[Company Name]
- Entrepreneurs.[Email Address]
- ProcessStatus.[Step Number]
- Status
- Entrepreneurs.[Date Status Changed]
- [Lead Types].[Lead Type]
- Province
- Product
- [Principals].[Principal] & \
- Industry
- OwnedBy
- Entrepreneurs.[Process Status ID]
- Entrepreneurs.[Date Record Created]
- [Delivery Locations].[Delivery Location]
- [Principals_1].[Principal] & \
- [Entrepreneur Company Programme Years].[Contract Start Date]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], [First Name] & \, [Entrepreneur Company].[Company Status ID], [Entrepreneur Company].[Company Name], Entrepreneurs.[Email Address], ProcessStatus.[Step Number], ProcessStatus.Status, Entrepreneurs.[Date Status Changed], [Lead Types].[Lead Type], Entrepreneurs.Province, Products.Product, [Principals].[Principal] & \, IndustryLookup.Industry, Entrepreneurs.OwnedBy, Entrepreneurs.[Process Status ID], Entrepreneurs.[Date Record Created], [Delivery Locations].[Delivery Location], [Principals_1].[Principal] & \, [Entrepreneur Company Programme Years].[Contract Start Date] FROM [IndustryLookup], [Entrepreneurs], [ProcessStatus], [Lead Types], [Products], [Entrepreneur Company], [Principals], [Principal Projects], [Principal Project Pillars], [Principal Projects], [Principals], [Delivery Locations], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects]
```
