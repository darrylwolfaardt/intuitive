# Query: SubQry Rpt Percent Dropoff After 1st Meeting Get More Than Step2

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Status History
- SubQry Rpt Percent Dropoff After 1st Meeting Get 1st Meeting EPs
- SubQry
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]

## Where Clause

```
(((ProcessStatus.[Step Number])>2))
```

## Order By

Entrepreneurs.[Entrepreneur ID]

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID] FROM [SubQry Rpt Percent Dropoff After 1st Meeting Get 1st Meeting EPs], [Entrepreneurs], [Entrepreneur Status History], [ProcessStatus] WHERE (((ProcessStatus.[Step Number])>2))
```
