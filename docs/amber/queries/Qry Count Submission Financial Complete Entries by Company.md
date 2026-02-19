# Query: Qry Count Submission Financial Complete Entries by Company

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Submissions

## Columns Selected

- Submissions.[Entrepreneur Company ID]
- Submissions.[Submission Status ID]
- Count(Submissions.[Submission ID])

## SQL

```sql
SELECT Submissions.[Entrepreneur Company ID], Submissions.[Submission Status ID], Count(Submissions.[Submission ID]) FROM [Submissions]
```
