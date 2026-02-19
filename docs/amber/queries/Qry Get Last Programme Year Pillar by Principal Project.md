# Query: Qry Get Last Programme Year Pillar by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Programme Years
- Entrepreneur Company Principal Projects
- Qry Sum Total Allocated by Entrepreneur Programme Year
- Qry
- Qry Get Last Programme Year ID by Company

## Columns Selected

- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- [Principal Project Pillars].[Principal Project ID]
- [Qry Get Last Programme Year ID by Company].[Entrepreneur Company ID]
- [Principal Project Pillars].[BBBEE Pillar]
- [Entrepreneur Company Programme Years].[Product ID]
- [Entrepreneur Company Programme Years].[Company Programme Year Status ID]
- [Entrepreneur Company Programme Years].[Date Status Changed]
- [Entrepreneur Company Programme Years].[Contract Start Date]

## Order By

[Principal Project Pillars].[Principal Project ID], [Qry Get Last Programme Year ID by Company].[Entrepreneur Company ID]

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], [Principal Project Pillars].[Principal Project ID], [Qry Get Last Programme Year ID by Company].[Entrepreneur Company ID], [Principal Project Pillars].[BBBEE Pillar], [Entrepreneur Company Programme Years].[Product ID], [Entrepreneur Company Programme Years].[Company Programme Year Status ID], [Entrepreneur Company Programme Years].[Date Status Changed], [Entrepreneur Company Programme Years].[Contract Start Date] FROM [Qry Get Last Programme Year ID by Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Qry Sum Total Allocated by Entrepreneur Programme Year]
```
