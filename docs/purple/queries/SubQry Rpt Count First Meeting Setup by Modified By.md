# Query: SubQry Rpt Count First Meeting Setup by Modified By

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Count First Meeting Setup Criteria
- SubQry

## Columns Selected

- [SubQry Count First Meeting Setup Criteria].[Delivery Location]
- [SubQry Count First Meeting Setup Criteria].[Status Modified By]
- Count([SubQry Count First Meeting Setup Criteria].[Entrepreneur Status ID])

## SQL

```sql
SELECT [SubQry Count First Meeting Setup Criteria].[Delivery Location], [SubQry Count First Meeting Setup Criteria].[Status Modified By], Count([SubQry Count First Meeting Setup Criteria].[Entrepreneur Status ID]) FROM [SubQry Count First Meeting Setup Criteria]
```
