# Query: SubQry Rpt Sum Principal Spend by Company

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Principal Projects
- Entrepreneur Company Principal Projects
- Submissions
- Submissions Principal Spend

## Columns Selected

- Submissions.[Submission Month]
- Submissions.[Submission Year]
- Submissions.[Entrepreneur Company ID]
- [Principal Projects].[Principal ID]
- Sum([Submissions Principal Spend].[Principal Spend])

## SQL

```sql
SELECT Submissions.[Submission Month], Submissions.[Submission Year], Submissions.[Entrepreneur Company ID], [Principal Projects].[Principal ID], Sum([Submissions Principal Spend].[Principal Spend]) FROM [Submissions], [Submissions Principal Spend], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Principal Projects]
```
