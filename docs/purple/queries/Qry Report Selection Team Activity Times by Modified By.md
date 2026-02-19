# Query: Qry Report Selection Team Activity Times by Modified By

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- ProcessStatus

## Columns Selected

- [Entrepreneur Status History].[Status Modified By]
- Status
- ProcessStatus.[Sort Order]
- Sum(ProcessStatus.[Time Unit])

## Where Clause

```
((([Entrepreneur Status History].[Date Status Changed])>=[Forms]![Frm Selection 
```

## Order By

[Entrepreneur Status History].[Status Modified By], ProcessStatus.[Sort Order]

## SQL

```sql
SELECT [Entrepreneur Status History].[Status Modified By], ProcessStatus.Status, ProcessStatus.[Sort Order], Sum(ProcessStatus.[Time Unit]) FROM [ProcessStatus], [Entrepreneur Status History] WHERE ((([Entrepreneur Status History].[Date Status Changed])>=[Forms]![Frm Selection 
```
