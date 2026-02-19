# Query: Qry Report Opal Calculate Percentage by Gender

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Report Opal Count Hired Employees by Gender
- Qry Report Opal Count Total Hired Employees
- Qry

## Columns Selected

- Gender
- [Qry Report Opal Count Hired Employees by Gender].[Gender Number]
- [Gender Number]/[Total Employees]

## SQL

```sql
SELECT [Qry Report Opal Count Hired Employees by Gender].Gender, [Qry Report Opal Count Hired Employees by Gender].[Gender Number], [Gender Number]/[Total Employees] FROM [Qry Report Opal Count Hired Employees by Gender], [Qry Report Opal Count Total Hired Employees]
```
