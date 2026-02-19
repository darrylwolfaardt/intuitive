# Query: SubQry Rpt Marketing EOI to Passed Panel Count Passed Panel

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs
- Temp Lead Type for Lead Report
- Temp

## Columns Selected

- Entrepreneurs.[Lead Type ID]
- Entrepreneurs.[PP Results]
- Count(Entrepreneurs.[Entrepreneur ID])

## SQL

```sql
SELECT Entrepreneurs.[Lead Type ID], Entrepreneurs.[PP Results], Count(Entrepreneurs.[Entrepreneur ID]) FROM [Temp Lead Type for Lead Report], [Entrepreneurs]
```
