# Query: Qry Report Detailed Movement by Principal Project

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Lead Types
- Entrepreneur Company
- Entrepreneur Company Programme Years
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- IIf(IsNull([Principal Project Pillars].[Principal Project ID]),[Recommended Prin
- Entrepreneurs.[Date Record Created]
- [Lead Types].[Lead Type]
- [First Name] & \
- [Entrepreneur Company].[Company Name]
- OwnedBy

## Where Clause

```
(((IIf(IsNull([Principal Project Pillars].[Principal Project ID]),[Recommended P
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], IIf(IsNull([Principal Project Pillars].[Principal Project ID]),[Recommended Prin, Entrepreneurs.[Date Record Created], [Lead Types].[Lead Type], [First Name] & \, [Entrepreneur Company].[Company Name], Entrepreneurs.OwnedBy FROM [Entrepreneurs], [Lead Types], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars] WHERE (((IIf(IsNull([Principal Project Pillars].[Principal Project ID]),[Recommended P
```
