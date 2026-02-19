# Query: Qry Update Contract Printed Box

**Type:** Update  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Principal Projects
- Temp Entrepreneur ID for Contract Mail Merge
- Temp

## Columns Selected

- True

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Contract Printed])=False))
```

## SQL

```sql
SELECT True FROM [Temp Entrepreneur ID for Contract Mail Merge], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company Principal Projects].[Contract Printed])=False))
```
