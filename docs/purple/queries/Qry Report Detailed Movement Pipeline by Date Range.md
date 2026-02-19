# Query: Qry Report Detailed Movement Pipeline by Date Range

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Lead Types
- Entrepreneur Company
- Entrepreneurs
- SubQry Rpt Detailed Movement Pipeline Date Range

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]
- [Lead Types].[Lead Type]
- [First Name] & \
- [Entrepreneur Company].[Company Name]
- Entrepreneurs.[Telephone Number]
- OwnedBy
- Notes

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], [Lead Types].[Lead Type], [First Name] & \, [Entrepreneur Company].[Company Name], Entrepreneurs.[Telephone Number], Entrepreneurs.OwnedBy, Entrepreneurs.Notes FROM [Entrepreneurs], [Lead Types], [Entrepreneur Company], [SubQry Rpt Detailed Movement Pipeline Date Range]
```
