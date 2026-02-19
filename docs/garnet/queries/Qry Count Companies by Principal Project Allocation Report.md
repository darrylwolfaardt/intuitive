# Query: Qry Count Companies by Principal Project Allocation Report

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal
- Principal Project Pillars
- Entrepreneur Company
- Entrepreneur Company Principal Projects

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Principal Project Pillars].[BBBEE Pillar]
- Count([Entrepreneur Company].[Entrepreneur Company ID])

## Where Clause

```
((([Entrepreneur Company].[Company Status ID])=1 Or ([Entrepreneur Company].[Com
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Principal Project Pillars].[BBBEE Pillar], Count([Entrepreneur Company].[Entrepreneur Company ID]) FROM [Principal Project Pillars], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Entrepreneur Company] WHERE ((([Entrepreneur Company].[Company Status ID])=1 Or ([Entrepreneur Company].[Com
```
