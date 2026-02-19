# Query: Qry Notifications Sent by Entrpreneur

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Notifications Sent

## Columns Selected

- [Entrepreneur Notifications Sent].[Notification Date]
- [Entrepreneur Notifications Sent].[Notification Type]
- [Entrepreneur Notifications Sent].[Entrepreneur ID]

## Where Clause

```
((([Entrepreneur Notifications Sent].[Entrepreneur ID])=[Forms]![Frm Entrepreneu
```

## Order By

[Entrepreneur Notifications Sent].[Notification Date]

## SQL

```sql
SELECT [Entrepreneur Notifications Sent].[Notification Date], [Entrepreneur Notifications Sent].[Notification Type], [Entrepreneur Notifications Sent].[Entrepreneur ID] FROM [Entrepreneur Notifications Sent] WHERE ((([Entrepreneur Notifications Sent].[Entrepreneur ID])=[Forms]![Frm Entrepreneu
```
