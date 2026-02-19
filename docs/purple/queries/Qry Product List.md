# Query: Qry Product List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Products
- Pipelines

## Columns Selected

- Products.[Product ID]
- Product
- Pipeline
- Products.[Pipeline ID]

## SQL

```sql
SELECT Products.[Product ID], Products.Product, Pipelines.Pipeline, Products.[Pipeline ID] FROM [Products], [Pipelines]
```
