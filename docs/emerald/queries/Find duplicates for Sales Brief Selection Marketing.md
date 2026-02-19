# Query: Find duplicates for Sales Brief Selection Marketing

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** Yes

## Tables Referenced

- Sales Brief Selection Marketing
- Sales

## Columns Selected

- [Sales Brief Selection Marketing].[Sales Brief ID]
- [Sales Brief Selection Marketing].[BBBEE Pillar]
- [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID]

## Where Clause

```
((([Sales Brief Selection Marketing].[Sales Brief ID]) In (SELECT [Sales Brief I
```

## Order By

[Sales Brief Selection Marketing].[Sales Brief ID], [Sales Brief Selection Marketing].[BBBEE Pillar]

## SQL

```sql
SELECT [Sales Brief Selection Marketing].[Sales Brief ID], [Sales Brief Selection Marketing].[BBBEE Pillar], [Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID] FROM [Sales Brief Selection Marketing] WHERE ((([Sales Brief Selection Marketing].[Sales Brief ID]) In (SELECT [Sales Brief I
```
