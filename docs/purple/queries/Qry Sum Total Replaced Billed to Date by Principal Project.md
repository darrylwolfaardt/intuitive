# Query: Qry Sum Total Replaced Billed to Date by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Entrepreneur Company Monthly Billings
- Entrepreneur Company
- Entrepreneur
- Entrepreneur Company Programme Years

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- Sum([Entrepreneur Company Monthly Billings].[Billing Amount])

## Where Clause

```
((([Entrepreneur Company].[Company Status ID])=4) AND (([Entrepreneur Company Pr
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], Sum([Entrepreneur Company Monthly Billings].[Billing Amount]) FROM [Entrepreneur Company Monthly Billings], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars] WHERE ((([Entrepreneur Company].[Company Status ID])=4) AND (([Entrepreneur Company Pr
```
