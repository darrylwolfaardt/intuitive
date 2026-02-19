# Query: Qry Product Guiding Sessions

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Guiding
- Guiding Sessions
- Product Guiding Sessions

## Columns Selected

- [Product Guiding Sessions].[Product ID]
- [Product Guiding Sessions].[Phase Number]
- [Guiding Sessions].[Session Type]
- [Product Guiding Sessions].[Number of Sessions]
- [Product Guiding Sessions].[Hours per Session]

## SQL

```sql
SELECT [Product Guiding Sessions].[Product ID], [Product Guiding Sessions].[Phase Number], [Guiding Sessions].[Session Type], [Product Guiding Sessions].[Number of Sessions], [Product Guiding Sessions].[Hours per Session] FROM [Guiding Sessions], [Product Guiding Sessions]
```
