# Query: Qry Report Opal Count Hired Employees by Employment Status

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Report Hired Employee List
- Qry

## Columns Selected

- [Qry Report Hired Employee List].[Company ID]
- [Qry Report Hired Employee List].[Employment Status]
- Count([Qry Report Hired Employee List].[Position Status ID])

## SQL

```sql
SELECT [Qry Report Hired Employee List].[Company ID], [Qry Report Hired Employee List].[Employment Status], Count([Qry Report Hired Employee List].[Position Status ID]) FROM [Qry Report Hired Employee List]
```
