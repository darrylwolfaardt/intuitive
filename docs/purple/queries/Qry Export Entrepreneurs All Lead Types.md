# Query: Qry Export Entrepreneurs All Lead Types

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Lead Types
- Entrepreneur Company
- TerminationReason
- UnqualifiedReason
- IndustryLookup
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]
- Entrepreneurs.[Lead Type ID]
- [Lead Types].[Lead Type]
- Province
- Industry
- [First Name] & \
- [Entrepreneur Company].[Company Name]
- Entrepreneurs.[Process Date]
- Status
- OwnedBy

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Lead Detail Report Date Di
```

## Order By

[Lead Types].[Lead Type], Entrepreneurs.Province, [First Name] & \

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], Entrepreneurs.[Lead Type ID], [Lead Types].[Lead Type], Entrepreneurs.Province, IndustryLookup.Industry, [First Name] & \, [Entrepreneur Company].[Company Name], Entrepreneurs.[Process Date], ProcessStatus.Status, Entrepreneurs.OwnedBy FROM [IndustryLookup], [Entrepreneurs], [Lead Types], [ProcessStatus], [Entrepreneur Company], [TerminationReason], [UnqualifiedReason] WHERE (((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Lead Detail Report Date Di
```
