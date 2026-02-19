# Query: Qry Count Current Entrepreneurs by Step for Purple

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Recommended Principal Project ID]
- ProcessStatus.[Step Number]
- Count(Entrepreneurs.[Entrepreneur ID])

## SQL

```sql
SELECT Entrepreneurs.[Recommended Principal Project ID], ProcessStatus.[Step Number], Count(Entrepreneurs.[Entrepreneur ID]) FROM [Entrepreneurs], [ProcessStatus]
```
