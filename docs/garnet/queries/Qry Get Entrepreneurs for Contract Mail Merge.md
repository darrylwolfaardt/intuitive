# Query: Qry Get Entrepreneurs for Contract Mail Merge

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs
- Entrepreneur Company Programme Years
- Entrepreneur Company
- Entrepreneur Company Principal Projects

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID]
- [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec
- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company Principal Projects].[Contract Printed]
- Entrepreneurs.[Process Status ID]
- [Entrepreneur Company].[Company Status ID]
- [Entrepreneur Company Programme Years].[Contract Start Date]
- [Entrepreneur Company Principal Projects].[Allocated Amount]

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Contract Printed])=False) AND ((En
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID], [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec, [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company Principal Projects].[Contract Printed], Entrepreneurs.[Process Status ID], [Entrepreneur Company].[Company Status ID], [Entrepreneur Company Programme Years].[Contract Start Date], [Entrepreneur Company Principal Projects].[Allocated Amount] FROM [Entrepreneurs], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company Principal Projects].[Contract Printed])=False) AND ((En
```
