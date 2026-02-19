# Query: Qry Report Entrepreneurs by Lead Type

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
- Status
- Entrepreneurs.[Lead Type ID]
- Industry
- [Lead Types].[Lead Type]
- Province
- [First Name] & \
- [Entrepreneur Company].[Company Name]
- \
- Entrepreneurs.[Process Date]
- Status
- Notes
- IIf([Entrepreneurs].[Process Status ID]=41,[Termination Reason],IIf([Entrepreneu
- OwnedBy
- [Lead Types].[Principal Project ID]

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=Forms![Frm Lead Detail Report Date Dial
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], [Lead Types].Status, Entrepreneurs.[Lead Type ID], IndustryLookup.Industry, [Lead Types].[Lead Type], Entrepreneurs.Province, [First Name] & \, [Entrepreneur Company].[Company Name], \, Entrepreneurs.[Process Date], ProcessStatus.Status, Entrepreneurs.Notes, IIf([Entrepreneurs].[Process Status ID]=41,[Termination Reason],IIf([Entrepreneu, Entrepreneurs.OwnedBy, [Lead Types].[Principal Project ID] FROM [IndustryLookup], [Entrepreneurs], [Lead Types], [ProcessStatus], [Entrepreneur Company], [TerminationReason], [UnqualifiedReason] WHERE (((Entrepreneurs.[Date Record Created])>=Forms![Frm Lead Detail Report Date Dial
```
