# Query: JB Qry Raizcorpossibles with terminated or unqualified EPs

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- CompanyStatus
- Entrepreneur Company
- ProcessStatus
- Entrepreneurs
- Delivery Locations

## Columns Selected

- Entrepreneurs.[Process Status ID]
- Status
- Entrepreneurs.[Date Status Changed]
- [Entrepreneur Company].[Company Status ID]
- Status
- [Entrepreneur Company].[Date Status Changed]
- [Delivery Locations].[Delivery Location]
- [Entrepreneur Company].[Company Name]
- Entrepreneurs.[First Name]
- Surname

## Where Clause

```
(((Entrepreneurs.[Process Status ID])<>91) AND (([Entrepreneur Company].[Company
```

## Order By

[Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT Entrepreneurs.[Process Status ID], ProcessStatus.Status, Entrepreneurs.[Date Status Changed], [Entrepreneur Company].[Company Status ID], CompanyStatus.Status, [Entrepreneur Company].[Date Status Changed], [Delivery Locations].[Delivery Location], [Entrepreneur Company].[Company Name], Entrepreneurs.[First Name], Entrepreneurs.Surname FROM [Entrepreneurs], [Entrepreneur Company], [ProcessStatus], [CompanyStatus], [Delivery Locations] WHERE (((Entrepreneurs.[Process Status ID])<>91) AND (([Entrepreneur Company].[Company
```
