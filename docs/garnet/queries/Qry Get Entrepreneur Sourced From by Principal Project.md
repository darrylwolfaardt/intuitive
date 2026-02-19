# Query: Qry Get Entrepreneur Sourced From by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Principal Project Pillar Sourced From
- Principal

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Principal Project Pillar Sourced From].[Entrepreneur Sourced]

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Principal Project Pillar Sourced From].[Entrepreneur Sourced] FROM [Principal Project Pillar Sourced From], [Principal Project Pillars]
```
