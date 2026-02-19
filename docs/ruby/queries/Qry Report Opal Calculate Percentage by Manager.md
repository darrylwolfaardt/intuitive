# Query: Qry Report Opal Calculate Percentage by Manager

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Report Opal Count Hired Employees by Manager
- Qry Report Opal Count Total Hired Employees
- Qry

## Columns Selected

- [Qry Report Opal Count Hired Employees by Manager].[Reporting To]
- [Qry Report Opal Count Hired Employees by Manager].[Manager Number]
- [Manager Number]/[Total Employees]

## SQL

```sql
SELECT [Qry Report Opal Count Hired Employees by Manager].[Reporting To], [Qry Report Opal Count Hired Employees by Manager].[Manager Number], [Manager Number]/[Total Employees] FROM [Qry Report Opal Count Hired Employees by Manager], [Qry Report Opal Count Total Hired Employees]
```
