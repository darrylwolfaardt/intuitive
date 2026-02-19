# Query: Qry Job Codes and Telephone Interview Question Categories List

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Telephone Interview Questions
- Telephone Interview Question Categories
- Job
- Job Code Telephone Interview Questions

## Columns Selected

- [Telephone Interview Question Categories].[Sort Order]
- [Job Code Telephone Interview Questions].[Job ID]
- [Telephone Interview Questions].[TI Question Category ID]
- [Telephone Interview Question Categories].[Telephone Interview Question Category

## Order By

[Telephone Interview Question Categories].[Sort Order]

## SQL

```sql
SELECT [Telephone Interview Question Categories].[Sort Order], [Job Code Telephone Interview Questions].[Job ID], [Telephone Interview Questions].[TI Question Category ID], [Telephone Interview Question Categories].[Telephone Interview Question Category FROM [Job Code Telephone Interview Questions], [Telephone Interview Questions], [Telephone Interview Question Categories]
```
