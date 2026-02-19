# Query: Qry Get People Poor Performance Checkins

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- People Poor Performance Checkin
- People

## Columns Selected

- [People Poor Performance Checkin].[People Poor Performance Checkin ID]
- [People Poor Performance Checkin].[People ID]
- [People Poor Performance Checkin].[Checkin Date]
- \

## Where Clause

```
((([People Poor Performance Checkin].[Checkin Date]) Is Not Null))
```

## SQL

```sql
SELECT [People Poor Performance Checkin].[People Poor Performance Checkin ID], [People Poor Performance Checkin].[People ID], [People Poor Performance Checkin].[Checkin Date], \ FROM [People Poor Performance Checkin] WHERE ((([People Poor Performance Checkin].[Checkin Date]) Is Not Null))
```
