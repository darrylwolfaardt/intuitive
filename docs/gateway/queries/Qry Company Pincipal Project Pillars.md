# Query: Qry Company Pincipal Project Pillars

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company Principal Projects
- Principal Project Pillars

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- [Principal Project Pillars].[BBBEE Pillar]

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], [Principal Project Pillars].[BBBEE Pillar] FROM [Entrepreneur Company Principal Projects], [Principal Project Pillars]
```
