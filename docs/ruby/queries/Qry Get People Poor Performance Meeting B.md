# Query: Qry Get People Poor Performance Meeting B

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
- [People Poor Work Performance].[Meeting B Date]
- \

## Where Clause

```
((([People Poor Work Performance].[Meeting B Date]) Is Not Null))
```

## SQL

```sql
SELECT [People Poor Work Performance].[People Poor Work Performance ID], [People Poor Work Performance].[People ID], [People Poor Work Performance].[Meeting B Date], \ FROM [People Poor Work Performance] WHERE ((([People Poor Work Performance].[Meeting B Date]) Is Not Null))
```
