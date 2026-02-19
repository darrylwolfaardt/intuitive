# Query: Qry Get Last Ignition Date by Company

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company Programme Years

## Columns Selected

- [Entrepreneur Company Programme Years].[Entrepreneur Company ID]
- Max([Entrepreneur Company Programme Years].[Ignition Date])

## Where Clause

```
((([Entrepreneur Company Programme Years].[Company Programme Year Status ID])<>6
```

## SQL

```sql
SELECT [Entrepreneur Company Programme Years].[Entrepreneur Company ID], Max([Entrepreneur Company Programme Years].[Ignition Date]) FROM [Entrepreneur Company Programme Years] WHERE ((([Entrepreneur Company Programme Years].[Company Programme Year Status ID])<>6
```
