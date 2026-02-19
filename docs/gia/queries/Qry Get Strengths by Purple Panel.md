# Query: Qry Get Strengths by Purple Panel

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Purple Panelists
- Purple Panels
- Purple Panelist Strengths
- Purple

## Columns Selected

- [Purple Panels].[Purple Panel ID]
- [Purple Panelist Strengths].[Purple Panelist Strengths]

## SQL

```sql
SELECT [Purple Panels].[Purple Panel ID], [Purple Panelist Strengths].[Purple Panelist Strengths] FROM [Purple Panels], [Purple Panelists], [Purple Panelist Strengths]
```
