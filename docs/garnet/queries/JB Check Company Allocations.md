# Query: JB Check Company Allocations

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- Principal Projects
- Entrepreneur Company
- Entrepreneur
- Principals
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company].[Company Name]
- [Entrepreneur Company Programme Years].[Company Programme Year Status ID]
- [Entrepreneur Company Programme Years].[Programme Year]
- [Entrepreneur Company Principal Projects].[Replacement Status]
- [Entrepreneur Company Principal Projects].[Replaced By]
- [Entrepreneur Company Principal Projects].[Replacement For]
- [Entrepreneur Company Principal Projects].[Allocated Amount]
- [Principal Project Pillars].[BBBEE Pillar]
- [Principal Projects].[Project Name]
- Principal

## Where Clause

```
((([Entrepreneur Company].[Entrepreneur Company ID])=17153))
```

## SQL

```sql
SELECT [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company].[Company Name], [Entrepreneur Company Programme Years].[Company Programme Year Status ID], [Entrepreneur Company Programme Years].[Programme Year], [Entrepreneur Company Principal Projects].[Replacement Status], [Entrepreneur Company Principal Projects].[Replaced By], [Entrepreneur Company Principal Projects].[Replacement For], [Entrepreneur Company Principal Projects].[Allocated Amount], [Principal Project Pillars].[BBBEE Pillar], [Principal Projects].[Project Name], Principals.Principal FROM [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Principal Projects], [Principals] WHERE ((([Entrepreneur Company].[Entrepreneur Company ID])=17153))
```
