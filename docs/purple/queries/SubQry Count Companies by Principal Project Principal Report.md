# Query: SubQry Count Companies by Principal Project Principal Report

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Entrepreneur Company
- Principal
- Entrepreneur Company Programme Years

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Entrepreneur Company].[Entrepreneur Company ID]

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Replacement Status])<>\"Replaced\"
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Entrepreneur Company].[Entrepreneur Company ID] FROM [Principal Project Pillars], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company Principal Projects].[Replacement Status])<>\"Replaced\"
```
