# Query: Qry Sum Total Spend by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Principal

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Principal Project Pillars].[Lump Sum Allocation]
- Sum([Principal Project Pillars].[Amount Sponsored])
- Sum([Principal Project Pillars].[Number of Companies Required])

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Principal Project Pillars].[Lump Sum Allocation], Sum([Principal Project Pillars].[Amount Sponsored]), Sum([Principal Project Pillars].[Number of Companies Required]) FROM [Principal Project Pillars]
```
