# Query: SubQry Rpt Marketing EOI to Passed Panel Count EOI

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Temp
- Entrepreneurs
- Temp Lead Type for Lead Report

## Columns Selected

- Entrepreneurs.[Lead Type ID]
- Count(Entrepreneurs.[Entrepreneur ID])

## SQL

```sql
SELECT Entrepreneurs.[Lead Type ID], Count(Entrepreneurs.[Entrepreneur ID]) FROM [Temp Lead Type for Lead Report], [Entrepreneurs]
```
