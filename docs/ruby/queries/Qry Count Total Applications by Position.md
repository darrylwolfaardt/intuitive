# Query: Qry Count Total Applications by Position

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Applications

## Columns Selected

- Applications.[Position ID]
- Count(Applications.[Application ID])

## SQL

```sql
SELECT Applications.[Position ID], Count(Applications.[Application ID]) FROM [Applications]
```
