# Query: Qry Report Entrepreneurs Modified by Date Range

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Edit History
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
- [First Name] & \
- Industry
- [Lead Types].[Lead Type]
- Province
- [Entrepreneur Company].[Company Name]
- \
- Entrepreneurs.[Process Date]
- Status
- IIf([Entrepreneurs].[Process Status ID]=41,[Termination Reason],IIf([Entrepreneu
- OwnedBy
- [Lead Types].[Principal Project ID]

## Where Clause

```
((([Entrepreneur Edit History].[Date Modified])>=[Forms]![Frm Reports Date Dialo
```

## Order By

[First Name] & \

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], [First Name] & \, IndustryLookup.Industry, [Lead Types].[Lead Type], Entrepreneurs.Province, [Entrepreneur Company].[Company Name], \, Entrepreneurs.[Process Date], ProcessStatus.Status, IIf([Entrepreneurs].[Process Status ID]=41,[Termination Reason],IIf([Entrepreneu, Entrepreneurs.OwnedBy, [Lead Types].[Principal Project ID] FROM [IndustryLookup], [Entrepreneurs], [Lead Types], [ProcessStatus], [Entrepreneur Edit History], [Entrepreneur Company], [TerminationReason], [UnqualifiedReason] WHERE ((([Entrepreneur Edit History].[Date Modified])>=[Forms]![Frm Reports Date Dialo
```
