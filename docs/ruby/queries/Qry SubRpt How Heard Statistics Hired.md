# Query: Qry SubRpt How Heard Statistics Hired

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Rpt How Heard Statistics Count Hired
- SubQry
- SubQry Rpt How Heard Statistics Count Hired by How Heard

## Columns Selected

- [SubQry Rpt How Heard Statistics Count Hired by How Heard].[How Heard About Posi
- [SubQry Rpt How Heard Statistics Count Hired by How Heard].[Number Hired]
- [SubQry Rpt How Heard Statistics Count Hired].[Total Hired]
- [Number Hired]/[Total Hired]

## SQL

```sql
SELECT [SubQry Rpt How Heard Statistics Count Hired by How Heard].[How Heard About Posi, [SubQry Rpt How Heard Statistics Count Hired by How Heard].[Number Hired], [SubQry Rpt How Heard Statistics Count Hired].[Total Hired], [Number Hired]/[Total Hired] FROM [SubQry Rpt How Heard Statistics Count Hired], [SubQry Rpt How Heard Statistics Count Hired by How Heard]
```
