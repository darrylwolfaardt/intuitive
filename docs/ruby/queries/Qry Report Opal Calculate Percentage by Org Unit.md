# Query: Qry Report Opal Calculate Percentage by Org Unit

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Report Opal Count Total Hired Employees
- Qry
- Qry Report Opal Count Hired Employees by Org Unit

## Columns Selected

- [Qry Report Opal Count Hired Employees by Org Unit].[Organisational Unit]
- [Qry Report Opal Count Hired Employees by Org Unit].[Org Unit Number]
- [Org Unit Number]/[Total Employees]

## SQL

```sql
SELECT [Qry Report Opal Count Hired Employees by Org Unit].[Organisational Unit], [Qry Report Opal Count Hired Employees by Org Unit].[Org Unit Number], [Org Unit Number]/[Total Employees] FROM [Qry Report Opal Count Hired Employees by Org Unit], [Qry Report Opal Count Total Hired Employees]
```
