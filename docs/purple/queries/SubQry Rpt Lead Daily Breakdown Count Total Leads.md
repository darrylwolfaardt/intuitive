# Query: SubQry Rpt Lead Daily Breakdown Count Total Leads

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Rpt Lead Daily Breakdown Criteria
- SubQry

## Columns Selected

- [SubQry Rpt Lead Daily Breakdown Criteria].[Date Record Created]
- [SubQry Rpt Lead Daily Breakdown Criteria].[Lead Type ID]
- [SubQry Rpt Lead Daily Breakdown Criteria].[Lead Type]
- Count([SubQry Rpt Lead Daily Breakdown Criteria].[Entrepreneur ID])

## SQL

```sql
SELECT [SubQry Rpt Lead Daily Breakdown Criteria].[Date Record Created], [SubQry Rpt Lead Daily Breakdown Criteria].[Lead Type ID], [SubQry Rpt Lead Daily Breakdown Criteria].[Lead Type], Count([SubQry Rpt Lead Daily Breakdown Criteria].[Entrepreneur ID]) FROM [SubQry Rpt Lead Daily Breakdown Criteria]
```
