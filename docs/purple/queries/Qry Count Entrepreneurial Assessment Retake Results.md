# Query: Qry Count Entrepreneurial Assessment Retake Results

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
(((Entrepreneurs.[EA Retake Date])>=[Forms]![Frm Reports Date Dialog]![StartDate
```

## SQL

```sql
SELECT Count(Entrepreneurs.[Entrepreneur ID]) FROM [Entrepreneurs] WHERE (((Entrepreneurs.[EA Retake Date])>=[Forms]![Frm Reports Date Dialog]![StartDate
```
