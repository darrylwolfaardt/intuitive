# Query: SubQry Count Meetings Dist Model Criteria

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- ProcessStatus
- Entrepreneurs

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur Status ID]
- Entrepreneurs.[Delivery Location ID]
- ProcessStatus_1.[Step Number]
- Entrepreneurs.[Distribution Model ID]
- [Entrepreneur Status History].[Date Status Changed]
- Status
- ProcessStatus.[Status Type]

## Where Clause

```
(((ProcessStatus_1.[Step Number])>=2 And (ProcessStatus_1.[Step Number])<=7) And
```

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur Status ID], Entrepreneurs.[Delivery Location ID], ProcessStatus_1.[Step Number], Entrepreneurs.[Distribution Model ID], [Entrepreneur Status History].[Date Status Changed], ProcessStatus.Status, ProcessStatus.[Status Type] FROM [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus], [ProcessStatus] WHERE (((ProcessStatus_1.[Step Number])>=2 And (ProcessStatus_1.[Step Number])<=7) And
```
