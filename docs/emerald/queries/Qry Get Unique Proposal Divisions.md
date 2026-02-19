# Query: Qry Get Unique Proposal Divisions

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Divisions Proposal
- Proposal Delivery Regions
- Proposal

## Columns Selected

- [Proposal Delivery Regions].[Proposal ID]
- Division

## SQL

```sql
SELECT [Proposal Delivery Regions].[Proposal ID], [Divisions Proposal].Division FROM [Proposal Delivery Regions], [Divisions Proposal]
```
