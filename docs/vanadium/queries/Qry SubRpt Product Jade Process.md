# Query: Qry SubRpt Product Jade Process

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Jade Process Steps
- Product Jade Process
- Jade

## Columns Selected

- [Product Jade Process].[Product ID]
- [Product Jade Process].[Step Number]
- [Jade Process Steps].[Jade Process Step]
- [Product Jade Process].[Jade Process Step Details]

## SQL

```sql
SELECT [Product Jade Process].[Product ID], [Product Jade Process].[Step Number], [Jade Process Steps].[Jade Process Step], [Product Jade Process].[Jade Process Step Details] FROM [Jade Process Steps], [Product Jade Process]
```
