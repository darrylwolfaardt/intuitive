# Query: Qry Job Code Training Modules

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Job
- Training Types
- Training Modules
- Job Code Training Modules
- Training Courses

## Columns Selected

- [Job Code Training Modules].[Sort Order]
- [Job Code Training Modules].[Job Code Training Module ID]
- [Job Code Training Modules].[Job ID]
- [Job Code Training Modules].[Training Type ID]
- [Training Types].[Training Type]
- Course
- Module
- [Training Modules].[Training Version]
- Assessment
- Quiz

## SQL

```sql
SELECT [Job Code Training Modules].[Sort Order], [Job Code Training Modules].[Job Code Training Module ID], [Job Code Training Modules].[Job ID], [Job Code Training Modules].[Training Type ID], [Training Types].[Training Type], [Training Courses].Course, [Training Modules].Module, [Training Modules].[Training Version], [Training Modules].Assessment, [Training Modules].Quiz FROM [Job Code Training Modules], [Training Types], [Training Courses], [Training Modules]
```
