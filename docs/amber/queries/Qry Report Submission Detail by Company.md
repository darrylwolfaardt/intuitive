# Query: Qry Report Submission Detail by Company

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Submissions

## Columns Selected

- Submissions.[Submission ID]
- Submissions.[Entrepreneur Company ID]
- Submissions.[Date Books Submitted]
- [Submission Month] & \
- Bookkeeper

## SQL

```sql
SELECT Submissions.[Submission ID], Submissions.[Entrepreneur Company ID], Submissions.[Date Books Submitted], [Submission Month] & \, Submissions.Bookkeeper FROM [Submissions]
```
