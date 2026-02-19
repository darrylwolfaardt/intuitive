# Query: Qry Get Last Note by Entrepreneur

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Notes
- Qry Get Last Note Date by Entrepreneur
- Qry

## Columns Selected

- [Entrepreneur Notes].[Entrepreneur ID]
- [Entrepreneur Notes].[Note Date]
- Notes

## SQL

```sql
SELECT [Entrepreneur Notes].[Entrepreneur ID], [Entrepreneur Notes].[Note Date], [Entrepreneur Notes].Notes FROM [Qry Get Last Note Date by Entrepreneur], [Entrepreneur Notes]
```
