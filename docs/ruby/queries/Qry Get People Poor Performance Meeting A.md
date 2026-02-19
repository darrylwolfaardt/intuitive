# Query: Qry Get People Poor Performance Meeting A

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- People
- People Poor Work Performance

## Columns Selected

- [People Poor Work Performance].[People Poor Work Performance ID]
- [People Poor Work Performance].[People ID]
- [People Poor Work Performance].[Meeting A Date]
- \

## Where Clause

```
((([People Poor Work Performance].[Meeting A Date]) Is Not Null))
```

## SQL

```sql
SELECT [People Poor Work Performance].[People Poor Work Performance ID], [People Poor Work Performance].[People ID], [People Poor Work Performance].[Meeting A Date], \ FROM [People Poor Work Performance] WHERE ((([People Poor Work Performance].[Meeting A Date]) Is Not Null))
```
