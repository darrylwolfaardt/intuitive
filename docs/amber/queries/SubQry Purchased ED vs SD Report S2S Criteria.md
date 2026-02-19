# Query: SubQry Purchased ED vs SD Report S2S Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company
- Principals
- Principal Project Pillars
- Entrepreneur Company Programme Years
- Client Tiers
- Principal Projects
- Entrepreneur Company Principal Projects
- Entrepreneurs

## Columns Selected

- [Principal Projects].[Principal Project ID]
- [Principal] & \
- [Client Tiers].[Client Tier]
- FYE

## Where Clause

```
((([Principal Project Pillars].[BBBEE Pillar])<>\"SD\") AND (([Entrepreneur Comp
```

## Order By

[Principal] & \

## SQL

```sql
SELECT [Principal Projects].[Principal Project ID], [Principal] & \, [Client Tiers].[Client Tier], Principals.FYE FROM [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Principal Projects], [Principals], [Client Tiers], [Entrepreneur Company], [Entrepreneurs] WHERE ((([Principal Project Pillars].[BBBEE Pillar])<>\"SD\") AND (([Entrepreneur Comp
```
