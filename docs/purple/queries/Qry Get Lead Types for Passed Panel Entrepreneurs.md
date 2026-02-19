# Query: Qry Get Lead Types for Passed Panel Entrepreneurs

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Lead Types
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Lead Type ID]
- [Lead Types].[Lead Source]
- Entrepreneurs.[PP Results]

## Where Clause

```
(((Entrepreneurs.[Date Panel Held])>=[Forms]![Frm Marketing Lead Report Date Dia
```

## SQL

```sql
SELECT Entrepreneurs.[Lead Type ID], [Lead Types].[Lead Source], Entrepreneurs.[PP Results] FROM [Entrepreneurs], [Lead Types], [ProcessStatus] WHERE (((Entrepreneurs.[Date Panel Held])>=[Forms]![Frm Marketing Lead Report Date Dia
```
