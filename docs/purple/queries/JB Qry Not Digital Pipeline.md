# Query: JB Qry Not Digital Pipeline

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- ProcessStatus
- Entrepreneurs
- Pipelines

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[First Name]
- Surname
- ProcessStatus.[Selection Type]
- Pipelines.[Selection Type]
- Pipeline
- Status
- Entrepreneurs.[Date Status Changed]

## Order By

Entrepreneurs.[Entrepreneur ID], Pipelines.[Selection Type]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[First Name], Entrepreneurs.Surname, ProcessStatus.[Selection Type], Pipelines.[Selection Type], Pipelines.Pipeline, ProcessStatus_1.Status, Entrepreneurs.[Date Status Changed] FROM [Entrepreneurs], [Entrepreneur Status History], [Pipelines], [ProcessStatus], [ProcessStatus]
```
