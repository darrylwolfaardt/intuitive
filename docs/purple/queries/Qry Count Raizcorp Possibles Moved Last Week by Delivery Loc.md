# Query: Qry Count Raizcorp Possibles Moved Last Week by Delivery Loc

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Temp Entrepreneur Steps
- Entrepreneur Company
- Temp
- Delivery Locations

## Columns Selected

- [Entrepreneur Company].[Company Delivery Location ID]
- [Delivery Locations].[Delivery Location]
- Count([Temp Entrepreneur Steps].[Entrepreneur Company ID])

## SQL

```sql
SELECT [Entrepreneur Company].[Company Delivery Location ID], [Delivery Locations].[Delivery Location], Count([Temp Entrepreneur Steps].[Entrepreneur Company ID]) FROM [Temp Entrepreneur Steps], [Entrepreneur Company], [Delivery Locations]
```
