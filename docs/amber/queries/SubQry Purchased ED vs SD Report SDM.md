# Query: SubQry Purchased ED vs SD Report SDM

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principals
- Principal Project Pillars
- Principal
- Client Tiers
- Principal Projects
- Qry Get Principal Projects for Purchased ED vs SD Report

## Columns Selected

- [Principal Projects].[Principal Project ID]
- [Principal] & \
- [Client Tiers].[Client Tier]
- FYE

## Where Clause

```
((([Principal Project Pillars].[BBBEE Pillar])=\"SD\"))
```

## Order By

[Principal] & \

## SQL

```sql
SELECT [Principal Projects].[Principal Project ID], [Principal] & \, [Client Tiers].[Client Tier], Principals.FYE FROM [Principal Project Pillars], [Principal Projects], [Principals], [Client Tiers], [Qry Get Principal Projects for Purchased ED vs SD Report] WHERE ((([Principal Project Pillars].[BBBEE Pillar])=\"SD\"))
```
