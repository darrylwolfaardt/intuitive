# Query: Qry Report Books Not Submitted Raizcorp Bookkeeper

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry
- Qry Get Companies Assigned Raizcorp Bookkeeper
- SubQry Rpt Books Not Submitted Raizcorp Bookkeeper

## Columns Selected

- [Qry Get Companies Assigned Raizcorp Bookkeeper].[Delivery Location]
- [Qry Get Companies Assigned Raizcorp Bookkeeper].[RC Bookkeeper Assigned]
- [Qry Get Companies Assigned Raizcorp Bookkeeper].[Company Name]

## Where Clause

```
((([SubQry Rpt Books Not Submitted Raizcorp Bookkeeper].[Entrepreneur Company ID
```

## Order By

[SubQry Rpt Books Not Submitted Raizcorp Bookkeeper].[Entrepreneur Company ID]

## SQL

```sql
SELECT [Qry Get Companies Assigned Raizcorp Bookkeeper].[Delivery Location], [Qry Get Companies Assigned Raizcorp Bookkeeper].[RC Bookkeeper Assigned], [Qry Get Companies Assigned Raizcorp Bookkeeper].[Company Name] FROM [Qry Get Companies Assigned Raizcorp Bookkeeper], [SubQry Rpt Books Not Submitted Raizcorp Bookkeeper] WHERE ((([SubQry Rpt Books Not Submitted Raizcorp Bookkeeper].[Entrepreneur Company ID
```
