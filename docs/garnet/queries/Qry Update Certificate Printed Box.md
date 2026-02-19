# Query: Qry Update Certificate Printed Box

**Type:** Update  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Temp Entrepreneur ID for Contract Mail Merge
- Temp

## Columns Selected

- True

## Where Clause

```
((([Entrepreneur Company Programme Years].[Certificate Printed])=False))
```

## SQL

```sql
SELECT True FROM [Temp Entrepreneur ID for Contract Mail Merge], [Entrepreneur Company Programme Years] WHERE ((([Entrepreneur Company Programme Years].[Certificate Printed])=False))
```
