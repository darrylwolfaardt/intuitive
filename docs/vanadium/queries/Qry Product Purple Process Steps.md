# Query: Qry Product Purple Process Steps

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Product Purple Process
- Purple Process Steps
- Product

## Columns Selected

- [Product Purple Process].[Product Purple Process ID]
- [Product Purple Process].[Product ID]
- [Purple Process Steps].[Purple Process Step]
- [Product Purple Process].[Step Number]
- [Product Purple Process].[Conditional on Step]
- [Product Purple Process].[Purple Process Step Details]

## SQL

```sql
SELECT [Product Purple Process].[Product Purple Process ID], [Product Purple Process].[Product ID], [Purple Process Steps].[Purple Process Step], [Product Purple Process].[Step Number], [Product Purple Process].[Conditional on Step], [Product Purple Process].[Purple Process Step Details] FROM [Product Purple Process], [Purple Process Steps]
```
