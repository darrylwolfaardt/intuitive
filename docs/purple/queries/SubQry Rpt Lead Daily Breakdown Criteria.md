# Query: SubQry Rpt Lead Daily Breakdown Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Lead Types
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Date Record Created]
- [Lead Types].[Lead Source]
- Entrepreneurs.[Lead Type ID]
- [Lead Types].[Lead Type]
- Entrepreneurs.[Process Status ID]
- ProcessStatus.[Step Number]
- Entrepreneurs.[Entrepreneur ID]

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=Forms![Frm Marketing Lead Report Date D
```

## SQL

```sql
SELECT Entrepreneurs.[Date Record Created], [Lead Types].[Lead Source], Entrepreneurs.[Lead Type ID], [Lead Types].[Lead Type], Entrepreneurs.[Process Status ID], ProcessStatus.[Step Number], Entrepreneurs.[Entrepreneur ID] FROM [Entrepreneurs], [Lead Types], [ProcessStatus] WHERE (((Entrepreneurs.[Date Record Created])>=Forms![Frm Marketing Lead Report Date D
```
