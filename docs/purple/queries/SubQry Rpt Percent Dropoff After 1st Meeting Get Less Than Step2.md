# Query: SubQry Rpt Percent Dropoff After 1st Meeting Get Less Than Step2

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Rpt Percent Dropoff After 1st Meeting Get 1st Meeting EPs
- SubQry Rpt Percent Dropoff After 1st Meeting Get More Than Step2
- SubQry
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneur

## Where Clause

```
((([SubQry Rpt Percent Dropoff After 1st Meeting Get More Than Step2].[Entrepren
```

## SQL

```sql
SELECT [SubQry Rpt Percent Dropoff After 1st Meeting Get 1st Meeting EPs].[Entrepreneur FROM [SubQry Rpt Percent Dropoff After 1st Meeting Get 1st Meeting EPs], [SubQry Rpt Percent Dropoff After 1st Meeting Get More Than Step2], [Entrepreneurs], [ProcessStatus] WHERE ((([SubQry Rpt Percent Dropoff After 1st Meeting Get More Than Step2].[Entrepren
```
