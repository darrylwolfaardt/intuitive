# Query: Qry Report Opal Calculate Percentage by Pay Point

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Report Opal Count Total Hired Employees
- Qry Report Opal Count Hired Employees by Pay Point
- Qry

## Columns Selected

- [Qry Report Opal Count Hired Employees by Pay Point].[Pay Point]
- [Qry Report Opal Count Hired Employees by Pay Point].[Pay Point Number]
- [Pay Point Number]/[Total Employees]

## SQL

```sql
SELECT [Qry Report Opal Count Hired Employees by Pay Point].[Pay Point], [Qry Report Opal Count Hired Employees by Pay Point].[Pay Point Number], [Pay Point Number]/[Total Employees] FROM [Qry Report Opal Count Hired Employees by Pay Point], [Qry Report Opal Count Total Hired Employees]
```
