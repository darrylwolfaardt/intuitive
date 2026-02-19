# Query: JB Reactivated EPs

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[First Name]
- Surname
- Entrepreneurs.[Date Record Created]
- [Entrepreneur Status History].[Process Status ID]
- [Entrepreneur Status History].[Date Status Changed]
- Entrepreneurs.[Process Status ID]
- Entrepreneurs.[Date Status Changed]

## Where Clause

```
((([Entrepreneur Status History].[Process Status ID])=29))
```

## Order By

Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[First Name], Entrepreneurs.Surname, [Entrepreneur Status History].[Date Status Changed]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[First Name], Entrepreneurs.Surname, Entrepreneurs.[Date Record Created], [Entrepreneur Status History].[Process Status ID], [Entrepreneur Status History].[Date Status Changed], Entrepreneurs.[Process Status ID], Entrepreneurs.[Date Status Changed] FROM [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus] WHERE ((([Entrepreneur Status History].[Process Status ID])=29))
```
