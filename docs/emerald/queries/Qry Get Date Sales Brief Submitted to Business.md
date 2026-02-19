# Query: Qry Get Date Sales Brief Submitted to Business

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales
- Sales Brief Status History

## Columns Selected

- [Sales Brief Status History].[Sales Brief ID]
- [Sales Brief Status History].[Sales Brief Status ID]
- [Sales Brief Status History].[Date Status Changed]

## Where Clause

```
((([Sales Brief Status History].[Sales Brief Status ID])=5))
```

## SQL

```sql
SELECT [Sales Brief Status History].[Sales Brief ID], [Sales Brief Status History].[Sales Brief Status ID], [Sales Brief Status History].[Date Status Changed] FROM [Sales Brief Status History] WHERE ((([Sales Brief Status History].[Sales Brief Status ID])=5))
```
