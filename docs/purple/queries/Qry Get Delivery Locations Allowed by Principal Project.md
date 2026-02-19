# Query: Qry Get Delivery Locations Allowed by Principal Project

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Principal
- Principal Project Pillar Delivery Location

## Columns Selected

- [Principal Project Pillars].[Principal Project ID]
- [Principal Project Pillar Delivery Location].[Delivery Location]

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project ID], [Principal Project Pillar Delivery Location].[Delivery Location] FROM [Principal Project Pillars], [Principal Project Pillar Delivery Location]
```
