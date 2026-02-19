# Query: SubQry Job Codes and Training Session Types List

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Training
- Job Code Training Sessions
- Training Types

## Columns Selected

- [Training Types].[Training Type]
- [Job Code Training Sessions].[Training Type ID]
- [Job Code Training Sessions].[Job ID]

## Order By

[Training Types].[Training Type]

## SQL

```sql
SELECT [Training Types].[Training Type], [Job Code Training Sessions].[Training Type ID], [Job Code Training Sessions].[Job ID] FROM [Training Types], [Job Code Training Sessions]
```
