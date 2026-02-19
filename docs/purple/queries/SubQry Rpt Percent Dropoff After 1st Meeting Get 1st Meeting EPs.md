# Query: SubQry Rpt Percent Dropoff After 1st Meeting Get 1st Meeting EPs

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- Entrepreneur

## Columns Selected

- [Entrepreneur Status History].[Entrepreneur ID]

## Where Clause

```
((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Reports Date
```

## Order By

[Entrepreneur Status History].[Entrepreneur ID]

## SQL

```sql
SELECT [Entrepreneur Status History].[Entrepreneur ID] FROM [Entrepreneur Status History] WHERE ((([Entrepreneur Status History].[Date Status Changed])>=Forms![Frm Reports Date
```
