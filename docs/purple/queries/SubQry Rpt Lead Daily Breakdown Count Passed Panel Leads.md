# Query: SubQry Rpt Lead Daily Breakdown Count Passed Panel Leads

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
- [SubQry Rpt Lead Daily Breakdown Criteria].[Step Number]

## SQL

```sql
SELECT [SubQry Rpt Lead Daily Breakdown Criteria].[Date Record Created], [SubQry Rpt Lead Daily Breakdown Criteria].[Lead Type ID], [SubQry Rpt Lead Daily Breakdown Criteria].[Lead Type], Count([SubQry Rpt Lead Daily Breakdown Criteria].[Entrepreneur ID]), [SubQry Rpt Lead Daily Breakdown Criteria].[Step Number] FROM [SubQry Rpt Lead Daily Breakdown Criteria]
```
