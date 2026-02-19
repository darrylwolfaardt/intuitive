# Query: Qry Count Entrepreneur Steps 1 to 7 Digital Process

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- vwPurpleGetEntrepreneursSteps1to7

## Columns Selected

- Count(vwPurpleGetEntrepreneursSteps1to7.[Entrepreneur ID])

## Where Clause

```
(((vwPurpleGetEntrepreneursSteps1to7.[Selection Type])=2))
```

## SQL

```sql
SELECT Count(vwPurpleGetEntrepreneursSteps1to7.[Entrepreneur ID]) FROM [vwPurpleGetEntrepreneursSteps1to7] WHERE (((vwPurpleGetEntrepreneursSteps1to7.[Selection Type])=2))
```
