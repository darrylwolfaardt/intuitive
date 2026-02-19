# Query: Qry Purple Meeting Action List

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Purple Meeting Actions
- Purple

## Columns Selected

- [Purple Meeting Actions].[Purple Meeting Action ID]
- [Purple Meeting Actions].[Date Created]
- [Purple Meeting Actions].[Principal Project Pillar ID]
- Priority
- Department
- Action
- [Purple Meeting Actions].[Due Date]
- [Purple Meeting Actions].[Date Completed]

## SQL

```sql
SELECT [Purple Meeting Actions].[Purple Meeting Action ID], [Purple Meeting Actions].[Date Created], [Purple Meeting Actions].[Principal Project Pillar ID], [Purple Meeting Actions].Priority, [Purple Meeting Actions].Department, [Purple Meeting Actions].Action, [Purple Meeting Actions].[Due Date], [Purple Meeting Actions].[Date Completed] FROM [Purple Meeting Actions]
```
