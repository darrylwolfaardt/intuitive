# Query: Qry Sum Total Sponsored by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal
- Principal Project Pillars

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- Sum([Principal Project Pillars].[Amount Sponsored])

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], Sum([Principal Project Pillars].[Amount Sponsored]) FROM [Principal Project Pillars]
```
