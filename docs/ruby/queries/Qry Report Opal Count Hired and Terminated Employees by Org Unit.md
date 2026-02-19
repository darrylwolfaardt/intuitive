# Query: Qry Report Opal Count Hired and Terminated Employees by Org Unit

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
- Count([Qry Report Hired and Terminated Employee List].[Position Status ID])

## SQL

```sql
SELECT [Qry Report Hired and Terminated Employee List].[Company ID], [Qry Report Hired and Terminated Employee List].[Organisational Unit], Count([Qry Report Hired and Terminated Employee List].[Position Status ID]) FROM [Qry Report Hired and Terminated Employee List]
```
