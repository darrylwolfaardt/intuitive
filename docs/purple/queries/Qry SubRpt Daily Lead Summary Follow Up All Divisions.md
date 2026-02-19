# Query: Qry SubRpt Daily Lead Summary Follow Up All Divisions

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneurs
- Distribution Models
- Delivery Locations

## Columns Selected

- Count(Entrepreneurs.[Entrepreneur ID])
- [Distribution Models].[Distribution Model]
- [Delivery Locations].[Delivery Location]

## Where Clause

```
(((Entrepreneurs.[Process Status ID])=1 Or (Entrepreneurs.[Process Status ID])=3
```

## SQL

```sql
SELECT Count(Entrepreneurs.[Entrepreneur ID]), [Distribution Models].[Distribution Model], [Delivery Locations].[Delivery Location] FROM [Entrepreneurs], [Delivery Locations], [Distribution Models] WHERE (((Entrepreneurs.[Process Status ID])=1 Or (Entrepreneurs.[Process Status ID])=3
```
