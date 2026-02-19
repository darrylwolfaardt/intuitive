# Query: SubQry Count Records Created Dist Model Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Delivery Location ID]
- Entrepreneurs.[Distribution Model ID]
- Entrepreneurs.[Date Record Created]

## Where Clause

```
(((Entrepreneurs.[Distribution Model ID])=Forms![Frm Reports Date Distribution M
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Delivery Location ID], Entrepreneurs.[Distribution Model ID], Entrepreneurs.[Date Record Created] FROM [Entrepreneurs] WHERE (((Entrepreneurs.[Distribution Model ID])=Forms![Frm Reports Date Distribution M
```
