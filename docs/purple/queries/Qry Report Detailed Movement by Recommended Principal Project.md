# Query: Qry Report Detailed Movement by Recommended Principal Project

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

- Entrepreneurs.[Recommended Principal Project ID]
- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]
- [Lead Types].[Lead Type]
- [First Name] & \
- [Entrepreneur Company].[Company Name]
- Entrepreneurs.[Telephone Number]
- OwnedBy
- Notes

## Where Clause

```
(((Entrepreneurs.[Recommended Principal Project ID])=[Forms]![Frm Detailed Movem
```

## SQL

```sql
SELECT Entrepreneurs.[Recommended Principal Project ID], Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], [Lead Types].[Lead Type], [First Name] & \, [Entrepreneur Company].[Company Name], Entrepreneurs.[Telephone Number], Entrepreneurs.OwnedBy, Entrepreneurs.Notes FROM [Entrepreneurs], [Lead Types], [Entrepreneur Company], [SubQry Rpt Detailed Movement Date Range] WHERE (((Entrepreneurs.[Recommended Principal Project ID])=[Forms]![Frm Detailed Movem
```
