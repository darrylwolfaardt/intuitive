# Query: Qry Report Entrepreneur List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Lead Types
- Principal Projects
- Products
- Entrepreneur Company
- Principals
- IndustryLookup
- ProcessStatus
- Entrepreneurs
- Delivery Locations

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- [Entrepreneur Company].[Company Status ID]
- [First Name] & \
- [Entrepreneur Company].[Company Name]
- Entrepreneurs.[Email Address]
- ProcessStatus.[Step Number]
- Status
- Entrepreneurs.[Date Status Changed]
- [Lead Types].[Lead Type]
- Province
- Product
- [Principal] & \
- Industry
- OwnedBy
- Entrepreneurs.[Process Status ID]
- Entrepreneurs.[Date Record Created]
- [Delivery Locations].[Delivery Location]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], [Entrepreneur Company].[Company Status ID], [First Name] & \, [Entrepreneur Company].[Company Name], Entrepreneurs.[Email Address], ProcessStatus.[Step Number], ProcessStatus.Status, Entrepreneurs.[Date Status Changed], [Lead Types].[Lead Type], Entrepreneurs.Province, Products.Product, [Principal] & \, IndustryLookup.Industry, Entrepreneurs.OwnedBy, Entrepreneurs.[Process Status ID], Entrepreneurs.[Date Record Created], [Delivery Locations].[Delivery Location] FROM [IndustryLookup], [Entrepreneurs], [ProcessStatus], [Lead Types], [Products], [Entrepreneur Company], [Principals], [Principal Projects], [Delivery Locations]
```
