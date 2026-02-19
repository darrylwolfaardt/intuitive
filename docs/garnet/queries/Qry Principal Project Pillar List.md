# Query: Qry Principal Project Pillar List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Principals
- Principal Projects

## Columns Selected

- [Principal Project Pillars].[Principal Project Pillar ID]
- [Principal] & \

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project Pillar ID], [Principal] & \ FROM [Principals], [Principal Projects], [Principal Project Pillars]
```
