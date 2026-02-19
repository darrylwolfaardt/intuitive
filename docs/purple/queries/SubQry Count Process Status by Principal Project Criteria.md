# Query: SubQry Count Process Status by Principal Project Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Temp Principal Project for Lead Report
- Lead Types
- TerminationReason
- UnqualifiedReason
- ProcessStatus
- Entrepreneurs
- Delivery Locations

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Date Record Created]
- Entrepreneurs.[Lead Type ID]
- [Lead Types].[Lead Type]
- Entrepreneurs.[Process Status ID]
- Status
- ProcessStatus.[Sort Order]
- ProcessStatus.[Step Number]
- Entrepreneurs.[Delivery Location ID]
- [Delivery Locations].[Delivery Location]
- UnqualifiedReason.[Unqualified Reason]
- TerminationReason.[Termination Reason]
- [Lead Types].[Principal Project ID]

## Where Clause

```
(((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Lead Report Date Dialog]![
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Date Record Created], Entrepreneurs.[Lead Type ID], [Lead Types].[Lead Type], Entrepreneurs.[Process Status ID], ProcessStatus.Status, ProcessStatus.[Sort Order], ProcessStatus.[Step Number], Entrepreneurs.[Delivery Location ID], [Delivery Locations].[Delivery Location], UnqualifiedReason.[Unqualified Reason], TerminationReason.[Termination Reason], [Lead Types].[Principal Project ID] FROM [Entrepreneurs], [Lead Types], [ProcessStatus], [Temp Principal Project for Lead Report], [TerminationReason], [Delivery Locations], [UnqualifiedReason] WHERE (((Entrepreneurs.[Date Record Created])>=[Forms]![Frm Lead Report Date Dialog]![
```
