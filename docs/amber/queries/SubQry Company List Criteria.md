# Query: SubQry Company List Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Amber Distribution Models
- Entrepreneur Company
- Entrepreneur Company Programme Years
- Amber Products
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Distribution Model ID]
- Entrepreneurs.[Entrepreneur Company ID]

## Where Clause

```
((([Entrepreneur Company Programme Years].[Company Programme Year Status ID])<>6
```

## SQL

```sql
SELECT Entrepreneurs.[Distribution Model ID], Entrepreneurs.[Entrepreneur Company ID] FROM [Entrepreneurs], [Amber Distribution Models], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Amber Products] WHERE ((([Entrepreneur Company Programme Years].[Company Programme Year Status ID])<>6
```
