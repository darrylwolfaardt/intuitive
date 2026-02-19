# Query: Qry Product Divisions Proposal

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Divisions Proposal
- Product
- Product Divisions Proposal

## Columns Selected

- [Product Divisions Proposal].[Product Division ID]
- [Product Divisions Proposal].[Product ID]
- Division

## SQL

```sql
SELECT [Product Divisions Proposal].[Product Division ID], [Product Divisions Proposal].[Product ID], [Divisions Proposal].Division FROM [Product Divisions Proposal], [Divisions Proposal]
```
