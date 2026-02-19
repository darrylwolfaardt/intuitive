# Query: SubQry Rpt Marketing EOI to Passed Panel Count Qualified Crit

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs
- Temp Lead Type for Lead Report
- Entrepreneur Status History
- Temp
- ProcessStatus

## Columns Selected

- Entrepreneurs.[Lead Type ID]
- Entrepreneurs.[Entrepreneur ID]

## Where Clause

```
(((ProcessStatus.[Step Number])>=2 And (ProcessStatus.[Step Number])<=7))
```

## SQL

```sql
SELECT Entrepreneurs.[Lead Type ID], Entrepreneurs.[Entrepreneur ID] FROM [Temp Lead Type for Lead Report], [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus] WHERE (((ProcessStatus.[Step Number])>=2 And (ProcessStatus.[Step Number])<=7))
```
