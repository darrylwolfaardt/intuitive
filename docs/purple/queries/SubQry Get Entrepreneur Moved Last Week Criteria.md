# Query: SubQry Get Entrepreneur Moved Last Week Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneur
- ProcessStatus
- vwPurpleGetEntrepreneursSteps1to7

## Columns Selected

- vwPurpleGetEntrepreneursSteps1to7.[Entrepreneur ID]
- vwPurpleGetEntrepreneursSteps1to7.[Delivery Location ID]
- vwPurpleGetEntrepreneursSteps1to7.[Delivery Location]
- ProcessStatus.[Step Number]
- vwPurpleGetEntrepreneursSteps1to7.[Selection Type]
- Min([Entrepreneur Status History].[Date Status Changed])

## SQL

```sql
SELECT vwPurpleGetEntrepreneursSteps1to7.[Entrepreneur ID], vwPurpleGetEntrepreneursSteps1to7.[Delivery Location ID], vwPurpleGetEntrepreneursSteps1to7.[Delivery Location], ProcessStatus.[Step Number], vwPurpleGetEntrepreneursSteps1to7.[Selection Type], Min([Entrepreneur Status History].[Date Status Changed]) FROM [Entrepreneur Status History], [ProcessStatus], [vwPurpleGetEntrepreneursSteps1to7]
```
