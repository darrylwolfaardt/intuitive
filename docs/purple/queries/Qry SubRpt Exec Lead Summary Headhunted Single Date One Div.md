# Query: Qry SubRpt Exec Lead Summary Headhunted Single Date One Div

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs

## Columns Selected

- Count(Entrepreneurs.[Entrepreneur ID])

## Where Clause

```
(((Entrepreneurs.[Division ID])=Forms![Frm Reports Single Date Division Dialog]!
```

## SQL

```sql
SELECT Count(Entrepreneurs.[Entrepreneur ID]) FROM [Entrepreneurs] WHERE (((Entrepreneurs.[Division ID])=Forms![Frm Reports Single Date Division Dialog]!
```
