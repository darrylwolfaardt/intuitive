# Query: Qry SubRpt Corhort Ignition Qty Year by Sales Brief

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales Brief Selection Marketing
- Sales

## Columns Selected

- [Sales Brief Selection Marketing].[Sales Brief ID]
- [Sales Brief Selection Marketing].[BBBEE Pillar]
- [Sales Brief Selection Marketing].[Cohort Ignition Qtr]
- [Sales Brief Selection Marketing].[Cohort Ignition Year]
- IIf(Not IsNull([Cohort Ignition Qtr]),[Cohort Ignition Qtr] & \

## SQL

```sql
SELECT [Sales Brief Selection Marketing].[Sales Brief ID], [Sales Brief Selection Marketing].[BBBEE Pillar], [Sales Brief Selection Marketing].[Cohort Ignition Qtr], [Sales Brief Selection Marketing].[Cohort Ignition Year], IIf(Not IsNull([Cohort Ignition Qtr]),[Cohort Ignition Qtr] & \ FROM [Sales Brief Selection Marketing]
```
