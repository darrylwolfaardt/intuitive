# Query: SubQry Count Records Created Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Reports Date Dialog]![Star
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created] FROM [Entrepreneurs] WHERE (((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Reports Date Dialog]![Star
```
