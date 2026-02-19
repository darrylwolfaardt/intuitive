# Query: Qry Opal Tag Programme Yr and Eligible for Graduation

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company
- Entrepreneur Company Programme Years

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID]
- [Entrepreneur Company Programme Years].[Programme Year]

## Order By

[Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company Programme Years].[Contract Start Date]

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID], [Entrepreneur Company Programme Years].[Programme Year] FROM [Entrepreneur Company], [Entrepreneur Company Programme Years]
```
