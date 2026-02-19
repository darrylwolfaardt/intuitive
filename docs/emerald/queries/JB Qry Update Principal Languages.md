# Query: JB Qry Update Principal Languages

**Type:** Delete  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principals
- Principals Sales

## Columns Selected

- [Principals Sales].[Principal ID]
- Language

## Where Clause

```
((([Principals Sales].Language) Is Not Null))
```

## SQL

```sql
SELECT [Principals Sales].[Principal ID], [Principals Sales].Language FROM [Principals Sales] WHERE ((([Principals Sales].Language) Is Not Null))
```
