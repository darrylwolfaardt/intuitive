# Query: Qry Rubric Metric Templates List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Rubric Metric Templates
- Rubric
- Metrics

## Columns Selected

- [Rubric Metric Templates].[Rubric Metric Template ID]
- [Rubric Metric Templates].[Rubric ID]
- [Rubric Metric Templates].[Metric ID]
- Metric
- [Rubric Metric Templates].[Metric Weight]
- Metrics.[Sort Order]

## Order By

[Rubric Metric Templates].[Rubric ID], Metrics.[Sort Order]

## SQL

```sql
SELECT [Rubric Metric Templates].[Rubric Metric Template ID], [Rubric Metric Templates].[Rubric ID], [Rubric Metric Templates].[Metric ID], Metrics.Metric, [Rubric Metric Templates].[Metric Weight], Metrics.[Sort Order] FROM [Rubric Metric Templates], [Metrics]
```
