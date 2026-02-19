# Query: Qry Get Pipeline Steps Between 1 and 8

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Pipelines Detail
- Pipelines
- ProcessStatus

## Columns Selected

- Pipelines.[Pipeline ID]
- Pipeline
- ProcessStatus.[Step Number]

## SQL

```sql
SELECT Pipelines.[Pipeline ID], Pipelines.Pipeline, ProcessStatus.[Step Number] FROM [Pipelines], [Pipelines Detail], [ProcessStatus]
```
