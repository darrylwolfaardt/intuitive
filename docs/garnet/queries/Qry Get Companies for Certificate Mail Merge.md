# Query: Qry Get Companies for Certificate Mail Merge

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
- [Entrepreneur Company Programme Years].[Certificate Printed]
- [Entrepreneur Company Programme Years].[Company Programme Year Status ID]
- [Entrepreneur Company Programme Years].[Date Status Changed]

## Where Clause

```
((([Entrepreneur Company Programme Years].[Certificate Printed])=False) AND (([E
```

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company Programme Years].[Entrepreneur Company Programme Years ID], [Entrepreneur Company Programme Years].[Certificate Printed], [Entrepreneur Company Programme Years].[Company Programme Year Status ID], [Entrepreneur Company Programme Years].[Date Status Changed] FROM [Entrepreneur Company], [Entrepreneur Company Programme Years] WHERE ((([Entrepreneur Company Programme Years].[Certificate Printed])=False) AND (([E
```
