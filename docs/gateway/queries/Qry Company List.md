# Query: Qry Company List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- CompanyStatus
- Entrepreneur Company
- SubQry Get EP Ready for Allocation Info by Company
- Delivery Locations

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company].[Company Name]
- [Delivery Locations].[Delivery Location]
- Status
- [Entrepreneur Company].[Date Status Changed]

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company].[Company Name], [Delivery Locations].[Delivery Location], CompanyStatus.Status, [Entrepreneur Company].[Date Status Changed] FROM [Entrepreneur Company], [CompanyStatus], [Delivery Locations], [SubQry Get EP Ready for Allocation Info by Company]
```
