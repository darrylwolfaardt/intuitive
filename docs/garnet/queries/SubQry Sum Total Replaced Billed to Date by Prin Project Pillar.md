# Query: SubQry Sum Total Replaced Billed to Date by Prin Project Pillar

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Entrepreneur Company
- Entrepreneur Company Monthly Billings
- Entrepreneur
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- Sum([Entrepreneur Company Monthly Billings].[Billing Amount])

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Replacement Status])=\"Needs Repla
```

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], Sum([Entrepreneur Company Monthly Billings].[Billing Amount]) FROM [Entrepreneur Company Monthly Billings], [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company Principal Projects].[Replacement Status])=\"Needs Repla
```
