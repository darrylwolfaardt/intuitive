# Query: SubQry Sum Total Replaced Selection Fee by Prin Project Pillar

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company
- Entrepreneur Company Programme Years
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- Sum([Entrepreneur Company Principal Projects].[Selection Fee])

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Replacement Status])=\"Needs Repla
```

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], Sum([Entrepreneur Company Principal Projects].[Selection Fee]) FROM [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company Principal Projects].[Replacement Status])=\"Needs Repla
```
