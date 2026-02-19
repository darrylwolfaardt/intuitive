# Query: Qry Rpt Sales Brief Past In Progress No Contract Number

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principals Sales
- Client Tiers
- Sales Brief Contract Numbers
- Sales Brief
- Sales
- Sales Brief Status

## Columns Selected

- [Sales Brief].[Date Created]
- [Sales Brief].[Sales Brief ID]
- [Sales Brief Contract Numbers].[Sales Brief ID]
- [Sales Brief].[Sales Brief Status ID]
- [Sales Brief Status].[Sales Brief Status]
- Principal
- Project
- [Sales Brief].[Contract FYE]
- [Sales Brief].[Verification Year]
- [Sales Brief].[Contract Start Date]

## Where Clause

```
((([Sales Brief Contract Numbers].[Sales Brief ID]) Is Null) AND (Not ([Sales Br
```

## SQL

```sql
SELECT [Sales Brief].[Date Created], [Sales Brief].[Sales Brief ID], [Sales Brief Contract Numbers].[Sales Brief ID], [Sales Brief].[Sales Brief Status ID], [Sales Brief Status].[Sales Brief Status], [Principals Sales].Principal, [Sales Brief].Project, [Sales Brief].[Contract FYE], [Sales Brief].[Verification Year], [Sales Brief].[Contract Start Date] FROM [Sales Brief], [Sales Brief Contract Numbers], [Sales Brief Status], [Principals Sales], [Client Tiers] WHERE ((([Sales Brief Contract Numbers].[Sales Brief ID]) Is Null) AND (Not ([Sales Br
```
