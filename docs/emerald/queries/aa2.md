# Query: aa2

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales Brief Selection Marketing
- Sales
- Sales Brief

## Columns Selected

- [Sales Brief].[Sales Brief ID]
- [Sales Brief].[Sales Brief Number]
- [Sales Brief].[Version Number]
- Max([Sales Brief Selection Marketing_1].[Sales Brief Selection Marketing ID])
- Max([Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID])
- Max([Sales Brief Selection Marketing_2].[Sales Brief Selection Marketing ID])

## Where Clause

```
((([Sales Brief Selection Marketing_1].[BBBEE Pillar])='ED' Or ([Sales Brief Sel
```

## SQL

```sql
SELECT [Sales Brief].[Sales Brief ID], [Sales Brief].[Sales Brief Number], [Sales Brief].[Version Number], Max([Sales Brief Selection Marketing_1].[Sales Brief Selection Marketing ID]), Max([Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID]), Max([Sales Brief Selection Marketing_2].[Sales Brief Selection Marketing ID]) FROM [Sales Brief], [Sales Brief Selection Marketing], [Sales Brief Selection Marketing], [Sales Brief Selection Marketing] WHERE ((([Sales Brief Selection Marketing_1].[BBBEE Pillar])='ED' Or ([Sales Brief Sel
```
