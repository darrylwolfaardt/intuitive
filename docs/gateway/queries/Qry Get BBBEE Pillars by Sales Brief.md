# Query: Qry Get BBBEE Pillars by Sales Brief

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales
- Sales Brief Selection Marketing

## Columns Selected

- [Sales Brief Selection Marketing].[Sales Brief ID]
- [Sales Brief Selection Marketing].[BBBEE Pillar]
- [Sales Brief Selection Marketing].[Cohort Ignition Qtr]
- [Sales Brief Selection Marketing].[Cohort Ignition Year]

## Where Clause

```
((([Sales Brief Selection Marketing].[BBBEE Pillar]) Is Not Null))
```

## SQL

```sql
SELECT [Sales Brief Selection Marketing].[Sales Brief ID], [Sales Brief Selection Marketing].[BBBEE Pillar], [Sales Brief Selection Marketing].[Cohort Ignition Qtr], [Sales Brief Selection Marketing].[Cohort Ignition Year] FROM [Sales Brief Selection Marketing] WHERE ((([Sales Brief Selection Marketing].[BBBEE Pillar]) Is Not Null))
```
