# Query: Qry Sum Time Tracker Minutes by Proposal

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Proposal Time Tracking
- Proposal

## Columns Selected

- [Proposal Time Tracking].[Proposal ID]
- Sum([Proposal Time Tracking].[Time Tracking Time])

## SQL

```sql
SELECT [Proposal Time Tracking].[Proposal ID], Sum([Proposal Time Tracking].[Time Tracking Time]) FROM [Proposal Time Tracking]
```
