# Query: Qry Sum Total Sponsorship by Principal Project Pillar

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- Sum(IIf(IsNull([Allocated Amount]),0,[Allocated Amount])+IIf(IsNull([Selection F

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Replacement Status]) Is Null Or ([
```

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], Sum(IIf(IsNull([Allocated Amount]),0,[Allocated Amount])+IIf(IsNull([Selection F FROM [Entrepreneur Company Principal Projects] WHERE ((([Entrepreneur Company Principal Projects].[Replacement Status]) Is Null Or ([
```
