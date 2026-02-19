# Query: SubQry Count Entrepreneurs by Principal Project Principal Report

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Entrepreneur Company Principal Projects
- Entrepreneur Company
- Entrepreneur Company Programme Years
- Entrepreneurs

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- Entrepreneurs.[Entrepreneur ID]

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Replacement Status])<>\"Replaced\"
```

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], Entrepreneurs.[Entrepreneur ID] FROM [Entrepreneurs], [Principal Project Pillars], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company Principal Projects].[Replacement Status])<>\"Replaced\"
```
