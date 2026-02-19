# Query: Qry Company Lump Sum Allocation List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Delivery Locations
- Entrepreneur Company
- Temp
- Temp Entrepreneur Company ID for Lump Sum Allocation
- CompanyStatus
- Products

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company].[Company Name]
- [Delivery Locations].[Delivery Location]
- Status
- Product

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company].[Company Name], [Delivery Locations].[Delivery Location], CompanyStatus.Status, Products.Product FROM [Temp Entrepreneur Company ID for Lump Sum Allocation], [Entrepreneur Company], [Delivery Locations], [CompanyStatus], [Products]
```
