# Query: SubQry Count Process Status by Delivery Location Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Lead Types
- TerminationReason
- UnqualifiedReason
- ProcessStatus
- Entrepreneurs
- Delivery Locations

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]
- Entrepreneurs.[Delivery Location ID]
- Entrepreneurs.[Lead Type ID]
- [Lead Types].[Lead Type]
- Entrepreneurs.[Process Status ID]
- Status
- ProcessStatus.[Sort Order]
- ProcessStatus.[Step Number]
- [Delivery Locations].[Delivery Location]
- UnqualifiedReason.[Unqualified Reason]
- TerminationReason.[Termination Reason]
- [Lead Types].[Principal Project ID]

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=Forms![Frm Lead Report Date Dialog]!Sta
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], Entrepreneurs.[Delivery Location ID], Entrepreneurs.[Lead Type ID], [Lead Types].[Lead Type], Entrepreneurs.[Process Status ID], ProcessStatus.Status, ProcessStatus.[Sort Order], ProcessStatus.[Step Number], [Delivery Locations].[Delivery Location], UnqualifiedReason.[Unqualified Reason], TerminationReason.[Termination Reason], [Lead Types].[Principal Project ID] FROM [Entrepreneurs], [Lead Types], [ProcessStatus], [TerminationReason], [Delivery Locations], [UnqualifiedReason] WHERE (((Entrepreneurs.[Date Record Created])>=Forms![Frm Lead Report Date Dialog]!Sta
```
