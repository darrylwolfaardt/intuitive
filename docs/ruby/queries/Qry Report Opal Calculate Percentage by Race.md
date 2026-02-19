# Query: Qry Report Opal Calculate Percentage by Race

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Report Opal Count Total Hired Employees
- Qry
- Qry Report Opal Count Hired Employees by Race

## Columns Selected

- Race
- [Qry Report Opal Count Hired Employees by Race].[Race Number]
- [Race Number]/[Total Employees]

## SQL

```sql
SELECT [Qry Report Opal Count Hired Employees by Race].Race, [Qry Report Opal Count Hired Employees by Race].[Race Number], [Race Number]/[Total Employees] FROM [Qry Report Opal Count Hired Employees by Race], [Qry Report Opal Count Total Hired Employees]
```
