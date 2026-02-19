# Query: SubQry Rpt Purple Panelists Sum Scores

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry
- SubQry Rpt Purple Panelists Summary Criteria

## Columns Selected

- [SubQry Rpt Purple Panelists Summary Criteria].[Purple Panelist]
- Sum([SubQry Rpt Purple Panelists Summary Criteria].[Purple Panelist Score])

## SQL

```sql
SELECT [SubQry Rpt Purple Panelists Summary Criteria].[Purple Panelist], Sum([SubQry Rpt Purple Panelists Summary Criteria].[Purple Panelist Score]) FROM [SubQry Rpt Purple Panelists Summary Criteria]
```
