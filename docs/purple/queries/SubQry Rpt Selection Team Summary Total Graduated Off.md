# Query: SubQry Rpt Selection Team Summary Total Graduated Off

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

## Where Clause

```
((([SubQry Rpt Selection Team Activity Summary Criteria].[Company Programme Year
```

## SQL

```sql
SELECT [SubQry Rpt Selection Team Activity Summary Criteria].[Delivery Location ID], Count([SubQry Rpt Selection Team Activity Summary Criteria].[Entrepreneur ID]) FROM [SubQry Rpt Selection Team Activity Summary Criteria] WHERE ((([SubQry Rpt Selection Team Activity Summary Criteria].[Company Programme Year
```
