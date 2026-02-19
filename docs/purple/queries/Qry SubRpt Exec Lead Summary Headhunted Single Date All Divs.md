# Query: Qry SubRpt Exec Lead Summary Headhunted Single Date All Divs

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
(((Entrepreneurs.[Headhunted By]) Is Not Null) And ((Entrepreneurs.[Date Record 
```

## SQL

```sql
SELECT Count(Entrepreneurs.[Entrepreneur ID]) FROM [Entrepreneurs] WHERE (((Entrepreneurs.[Headhunted By]) Is Not Null) And ((Entrepreneurs.[Date Record 
```
