# Query: Qry Principal Projects No Marketing Campaign

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal
- Principal Projects
- Marketing Campaigns
- Principals

## Columns Selected

- [Principal Projects].[Principal Project ID]
- [Principal Projects].[Sales Brief ID]
- [Principal Projects].[Sales Brief Number]
- [Principal] & \
- [Principal Projects].[Solutions Architect]
- [Principal Projects].[Brief Date]
- [Principal Projects].[Version Number]

## Where Clause

```
((([Principal Projects].[Sales Brief Number]) Is Not Null) AND (([Marketing Camp
```

## Order By

[Principal] & \

## SQL

```sql
SELECT [Principal Projects].[Principal Project ID], [Principal Projects].[Sales Brief ID], [Principal Projects].[Sales Brief Number], [Principal] & \, [Principal Projects].[Solutions Architect], [Principal Projects].[Brief Date], [Principal Projects].[Version Number] FROM [Principal Projects], [Marketing Campaigns], [Principals] WHERE ((([Principal Projects].[Sales Brief Number]) Is Not Null) AND (([Marketing Camp
```
