# Query: SubQry Count Current Active Companies Total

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

- Entrepreneurs.[Entrepreneur Company ID]

## Where Clause

```
((([Entrepreneur Company Programme Years].[Contract Start Date])<Date()) AND (([
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur Company ID] FROM [Entrepreneurs], [Principal Project Pillars], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company Programme Years].[Contract Start Date])<Date()) AND (([
```
