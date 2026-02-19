# Query: SubQry Count ED or SD Companies Bought From by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Programme Years
- Entrepreneur Company Principal Projects
- Submissions
- Submissions Principal Spend

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Entrepreneur Company Programme Years].[Entrepreneur Company ID]

## Where Clause

```
((([Principal Project Pillars].[BBBEE Pillar])=\"ED\" Or ([Principal Project Pil
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Entrepreneur Company Programme Years].[Entrepreneur Company ID] FROM [Submissions Principal Spend], [Entrepreneur Company Principal Projects], [Entrepreneur Company Programme Years], [Principal Project Pillars] WHERE ((([Principal Project Pillars].[BBBEE Pillar])=\"ED\" Or ([Principal Project Pil
```
