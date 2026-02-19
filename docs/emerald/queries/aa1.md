# Query: aa1

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales Brief Selection Marketing
- Sales
- Sales Brief Status
- Sales Brief

## Columns Selected

- [Sales Brief].[Sales Brief ID]
- [Sales Brief].[Sales Brief Number]
- [Sales Brief].[Version Number]
- Project
- [Sales Brief Status].[Sales Brief Status]
- [Sales Brief].[Date Created]
- Count([Sales Brief Selection Marketing].[Sales Brief ID])
- Min([Sales Brief Selection Marketing].[BBBEE Pillar])
- Min([Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID])
- Max([Sales Brief Selection Marketing].[BBBEE Pillar])
- Max([Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID])

## SQL

```sql
SELECT [Sales Brief].[Sales Brief ID], [Sales Brief].[Sales Brief Number], [Sales Brief].[Version Number], [Sales Brief].Project, [Sales Brief Status].[Sales Brief Status], [Sales Brief].[Date Created], Count([Sales Brief Selection Marketing].[Sales Brief ID]), Min([Sales Brief Selection Marketing].[BBBEE Pillar]), Min([Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID]), Max([Sales Brief Selection Marketing].[BBBEE Pillar]), Max([Sales Brief Selection Marketing].[Sales Brief Selection Marketing ID]) FROM [Sales Brief], [Sales Brief Selection Marketing], [Sales Brief Status]
```
