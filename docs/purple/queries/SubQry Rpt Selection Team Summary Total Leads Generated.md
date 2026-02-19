# Query: SubQry Rpt Selection Team Summary Total Leads Generated

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Rpt Selection Team Activity Summary Criteria
- SubQry

## Columns Selected

- [SubQry Rpt Selection Team Activity Summary Criteria].[Delivery Location ID]
- Count([SubQry Rpt Selection Team Activity Summary Criteria].[Entrepreneur ID])

## SQL

```sql
SELECT [SubQry Rpt Selection Team Activity Summary Criteria].[Delivery Location ID], Count([SubQry Rpt Selection Team Activity Summary Criteria].[Entrepreneur ID]) FROM [SubQry Rpt Selection Team Activity Summary Criteria]
```
