# Query: Qry Product Learning Sessions

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Learning
- Learning Sessions
- Product Learning Sessions

## Columns Selected

- [Product Learning Sessions].[Product ID]
- [Product Learning Sessions].[Phase Number]
- [Learning Sessions].[Session Type]
- [Product Learning Sessions].[Number of Sessions]
- [Product Learning Sessions].[Hours per Session]

## SQL

```sql
SELECT [Product Learning Sessions].[Product ID], [Product Learning Sessions].[Phase Number], [Learning Sessions].[Session Type], [Product Learning Sessions].[Number of Sessions], [Product Learning Sessions].[Hours per Session] FROM [Learning Sessions], [Product Learning Sessions]
```
