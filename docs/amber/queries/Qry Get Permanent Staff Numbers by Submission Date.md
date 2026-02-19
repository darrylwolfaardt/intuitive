# Query: Qry Get Permanent Staff Numbers by Submission Date

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Submissions
- MonthLkUp

## Columns Selected

- Submissions.[Entrepreneur Company ID]
- Submissions.[Submission Month]
- Submissions.[Submission Year]
- DateSerial([Submission Year],[Month Number],1)
- Submissions.[Permanent Staff]

## SQL

```sql
SELECT Submissions.[Entrepreneur Company ID], Submissions.[Submission Month], Submissions.[Submission Year], DateSerial([Submission Year],[Month Number],1), Submissions.[Permanent Staff] FROM [Submissions], [MonthLkUp]
```
