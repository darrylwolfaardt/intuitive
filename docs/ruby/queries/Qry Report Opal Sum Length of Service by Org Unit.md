# Query: Qry Report Opal Sum Length of Service by Org Unit

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Report Hired and Terminated Employee List
- Qry

## Columns Selected

- [Qry Report Hired and Terminated Employee List].[Company ID]
- [Qry Report Hired and Terminated Employee List].[Organisational Unit]
- Sum([Qry Report Hired and Terminated Employee List].[Length of Service])

## SQL

```sql
SELECT [Qry Report Hired and Terminated Employee List].[Company ID], [Qry Report Hired and Terminated Employee List].[Organisational Unit], Sum([Qry Report Hired and Terminated Employee List].[Length of Service]) FROM [Qry Report Hired and Terminated Employee List]
```
