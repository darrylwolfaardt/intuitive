# Query: Qry Count Number SD Allocated by Principal Project Pillar

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Principal Projects
- Principal
- Principal Project Pillars

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Principal Project Pillars].[BBBEE Pillar]
- Count([Entrepreneur Company Principal Projects].[Entrepreneur Company Principal 

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Principal Project Pillars].[BBBEE Pillar], Count([Entrepreneur Company Principal Projects].[Entrepreneur Company Principal  FROM [Principal Project Pillars], [Entrepreneur Company Principal Projects]
```
