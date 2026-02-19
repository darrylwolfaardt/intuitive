# Query: Qry Report Marketing Sub Campaign Expire 2 Days

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Marketing
- Marketing Campaigns
- Principal Projects
- Marketing Sub Campaigns
- Principals

## Columns Selected

- [Marketing Sub Campaigns].[Marketing Sub Campaign ID]

## Where Clause

```
(((DateDiff(\"d\",Date(),[Marketing Sub Campaign End Date]))>0 And (DateDiff(\"d
```

## SQL

```sql
SELECT [Marketing Sub Campaigns].[Marketing Sub Campaign ID] FROM [Marketing Campaigns], [Marketing Sub Campaigns], [Principal Projects], [Principals] WHERE (((DateDiff(\"d\",Date(),[Marketing Sub Campaign End Date]))>0 And (DateDiff(\"d
```
