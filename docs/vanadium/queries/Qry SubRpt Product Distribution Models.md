# Query: Qry SubRpt Product Distribution Models

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Distribution Models
- Product
- Product Distribution Models

## Columns Selected

- [Product Distribution Models].[Product Distributions ID]
- [Product Distribution Models].[Product ID]
- [Distribution Models].[Distribution Model]

## SQL

```sql
SELECT [Product Distribution Models].[Product Distributions ID], [Product Distribution Models].[Product ID], [Distribution Models].[Distribution Model] FROM [Product Distribution Models], [Distribution Models]
```
