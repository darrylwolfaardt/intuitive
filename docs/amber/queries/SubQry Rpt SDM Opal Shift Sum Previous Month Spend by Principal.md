# Query: SubQry Rpt SDM Opal Shift Sum Previous Month Spend by Principal

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Principal Project Pillars
- Principals
- Entrepreneur Company Programme Years
- MonthLkUp
- Principal Projects
- Entrepreneur Company Principal Projects
- Submissions
- Submissions Principal Spend

## Columns Selected

- [Principal Projects].[Principal ID]
- Principal
- [Principal Projects].[Client Tier ID]
- Submissions.[Submission Year]
- Submissions.[Submission Month]
- Sum([Submissions Principal Spend].[Principal Spend])

## Order By

Principals.Principal

## SQL

```sql
SELECT [Principal Projects].[Principal ID], Principals.Principal, [Principal Projects].[Client Tier ID], Submissions.[Submission Year], Submissions.[Submission Month], Sum([Submissions Principal Spend].[Principal Spend]) FROM [Entrepreneur Company Principal Projects], [Submissions], [Submissions Principal Spend], [Principal Project Pillars], [Principal Projects], [Principals], [Entrepreneur Company Programme Years], [MonthLkUp]
```
