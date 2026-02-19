# Query: SubQry Rpt Purple Panelists Attended

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Rpt Purple Panelists Summary Criteria

## Columns Selected

- [SubQry Rpt Purple Panelists Summary Criteria].[Purple Panelist]
- Convener
- Count([SubQry Rpt Purple Panelists Summary Criteria].[Entrepreneur ID])

## SQL

```sql
SELECT [SubQry Rpt Purple Panelists Summary Criteria].[Purple Panelist], [SubQry Rpt Purple Panelists Summary Criteria].Convener, Count([SubQry Rpt Purple Panelists Summary Criteria].[Entrepreneur ID]) FROM [SubQry Rpt Purple Panelists Summary Criteria]
```
