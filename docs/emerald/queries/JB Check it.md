# Query: JB Check it

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales
- Sales Brief

## Columns Selected

- [Sales Brief].[Store Standard Marketing Budget]
- [Sales Brief].[Sales Brief ID]
- [Sales Brief].[Sales Brief Status ID]
- [Sales Brief].[Date Created]

## Where Clause

```
((([Sales Brief].[Store Standard Marketing Budget]) Is Not Null))
```

## SQL

```sql
SELECT [Sales Brief].[Store Standard Marketing Budget], [Sales Brief].[Sales Brief ID], [Sales Brief].[Sales Brief Status ID], [Sales Brief].[Date Created] FROM [Sales Brief] WHERE ((([Sales Brief].[Store Standard Marketing Budget]) Is Not Null))
```
