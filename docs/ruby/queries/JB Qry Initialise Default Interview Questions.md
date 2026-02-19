# Query: JB Qry Initialise Default Interview Questions

**Type:** Delete  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Telephone Interview Questions
- Job Codes
- Job

## Columns Selected

- [Job Codes].[Job ID]
- [Telephone Interview Questions].[Telephone Interview Question ID]

## Where Clause

```
((([Telephone Interview Questions].[Default Question])=True) AND (([Job Codes].A
```

## Order By

[Job Codes].[Job ID], [Telephone Interview Questions].[Telephone Interview Question ID]

## SQL

```sql
SELECT [Job Codes].[Job ID], [Telephone Interview Questions].[Telephone Interview Question ID] FROM [Job Codes], [Telephone Interview Questions] WHERE ((([Telephone Interview Questions].[Default Question])=True) AND (([Job Codes].A
```
