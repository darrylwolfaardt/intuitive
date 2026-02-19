# Query: Qry Report Principal Spend by Principal YTD

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Principal Project Pillars
- Principals
- Entrepreneur Company Programme Years
- Principal Projects
- Entrepreneur Company Principal Projects
- Submissions
- Submissions Principal Spend

## Columns Selected

- Submissions.[Submission Year]
- Principal
- Sum([Submissions Principal Spend].[Principal Spend])

## Order By

Principals.Principal

## SQL

```sql
SELECT Submissions.[Submission Year], Principals.Principal, Sum([Submissions Principal Spend].[Principal Spend]) FROM [Entrepreneur Company Principal Projects], [Submissions], [Submissions Principal Spend], [Principal Project Pillars], [Principal Projects], [Principals], [Entrepreneur Company Programme Years]
```
