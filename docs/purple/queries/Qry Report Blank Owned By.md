# Query: Qry Report Blank Owned By

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Lead Types
- Products
- Entrepreneur Company
- ProcessStatus
- Entrepreneurs

## Columns Selected

- [First Name] & \
- [Entrepreneur Company].[Company Name]
- Entrepreneurs.[Date Record Created]
- ProcessStatus.[Step Number]
- Status
- Entrepreneurs.[Date Status Changed]
- [Lead Types].[Lead Type]
- ProcessStatus.[Step Number]
- OwnedBy
- Entrepreneurs.[Date Modified]

## Where Clause

```
(((ProcessStatus.[Step Number])>=2 And (ProcessStatus.[Step Number])<=8) AND ((E
```

## Order By

[First Name] & \, [Entrepreneur Company].[Company Name]

## SQL

```sql
SELECT [First Name] & \, [Entrepreneur Company].[Company Name], Entrepreneurs.[Date Record Created], ProcessStatus.[Step Number], ProcessStatus.Status, Entrepreneurs.[Date Status Changed], [Lead Types].[Lead Type], ProcessStatus.[Step Number], Entrepreneurs.OwnedBy, Entrepreneurs.[Date Modified] FROM [Entrepreneurs], [ProcessStatus], [Lead Types], [Products], [Entrepreneur Company] WHERE (((ProcessStatus.[Step Number])>=2 And (ProcessStatus.[Step Number])<=8) AND ((E
```
