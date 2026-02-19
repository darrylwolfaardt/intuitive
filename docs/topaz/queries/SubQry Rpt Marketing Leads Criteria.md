# Query: SubQry Rpt Marketing Leads Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs
- Entrepreneur Company
- ProcessStatus
- Lead Types

## Columns Selected

- Entrepreneurs.[Date Record Created]
- [Lead Types].[Lead Source]
- Entrepreneurs.[Lead Type ID]
- [Lead Types].[Lead Type]
- Entrepreneurs.[Process Status ID]
- ProcessStatus.[Step Number]
- Entrepreneurs.[Entrepreneur ID]
- [Entrepreneur Company].[Company Status ID]

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=Forms![Frm Marketing Lead Report Date D
```

## SQL

```sql
SELECT Entrepreneurs.[Date Record Created], [Lead Types].[Lead Source], Entrepreneurs.[Lead Type ID], [Lead Types].[Lead Type], Entrepreneurs.[Process Status ID], ProcessStatus.[Step Number], Entrepreneurs.[Entrepreneur ID], [Entrepreneur Company].[Company Status ID] FROM [Entrepreneurs], [Lead Types], [ProcessStatus], [Entrepreneur Company] WHERE (((Entrepreneurs.[Date Record Created])>=Forms![Frm Marketing Lead Report Date D
```
