# Query: SubQry Job Code Training Sessions NOT in the List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Job Code Training Sessions
- Job

## Columns Selected

- [Job Code Training Sessions].[Job Code Training Session ID]
- [Job Code Training Sessions].[Job ID]
- [Job Code Training Sessions].[Training Session ID]

## Where Clause

```
((([Job Code Training Sessions].[Job ID])=[Forms]![Frm View Job Code Training Mo
```

## SQL

```sql
SELECT [Job Code Training Sessions].[Job Code Training Session ID], [Job Code Training Sessions].[Job ID], [Job Code Training Sessions].[Training Session ID] FROM [Job Code Training Sessions] WHERE ((([Job Code Training Sessions].[Job ID])=[Forms]![Frm View Job Code Training Mo
```
