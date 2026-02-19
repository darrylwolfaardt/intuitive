# Query: Qry Report Detailed Movement by Date Range

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Rpt Detailed Movement Date Range
- Lead Types
- Entrepreneur Company
- Entrepreneurs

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
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], [Lead Types].[Lead Type], [First Name] & \, [Entrepreneur Company].[Company Name], Entrepreneurs.[Telephone Number], Entrepreneurs.OwnedBy, Entrepreneurs.Notes FROM [Entrepreneurs], [Lead Types], [SubQry Rpt Detailed Movement Date Range], [Entrepreneur Company]
```
