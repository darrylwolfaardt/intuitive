# Query: Qry Development Journey

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- People Training Modules
- Positions
- Training Modules
- People
- Job Code Training Modules
- Job Codes
- People Training Module Status
- Training Courses
- Training Types

## Columns Selected

- [People].[First Name] & \
- Job
- [Training Types].[Training Type]
- Course
- Module
- [People Training Module Status].[People Training Module Status]
- [People Training Modules].[Date Scheduled]
- [People Training Modules].[Date Completed]
- [People Training Modules].[Training Version]
- [People Training Modules].[Quiz Score]
- [People Training Modules].[Assessment Score]
- [People_1].[First Name] & \
- People.[People ID]

## SQL

```sql
SELECT [People].[First Name] & \, [Job Codes].Job, [Training Types].[Training Type], [Training Courses].Course, [Training Modules].Module, [People Training Module Status].[People Training Module Status], [People Training Modules].[Date Scheduled], [People Training Modules].[Date Completed], [People Training Modules].[Training Version], [People Training Modules].[Quiz Score], [People Training Modules].[Assessment Score], [People_1].[First Name] & \, People.[People ID] FROM [People], [Training Modules], [Training Courses], [Training Types], [People Training Modules], [Job Code Training Modules], [People], [People Training Module Status], [Job Codes], [Positions]
```
