# Query: SubQry Rpt Headhunting Count Qualified by Owned By

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- SubQry Rpt Headhunting by Owned By Date Range Criteria
- SubQry

## Columns Selected

- [SubQry Rpt Headhunting by Owned By Date Range Criteria].[Headhunted By]
- Count([SubQry Rpt Headhunting by Owned By Date Range Criteria].[Entrepreneur ID]

## Where Clause

```
((([SubQry Rpt Headhunting by Owned By Date Range Criteria].[Process Status ID])
```

## SQL

```sql
SELECT [SubQry Rpt Headhunting by Owned By Date Range Criteria].[Headhunted By], Count([SubQry Rpt Headhunting by Owned By Date Range Criteria].[Entrepreneur ID] FROM [SubQry Rpt Headhunting by Owned By Date Range Criteria] WHERE ((([SubQry Rpt Headhunting by Owned By Date Range Criteria].[Process Status ID])
```
