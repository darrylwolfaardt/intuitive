# Query: SubQry Rpt Count Entrepreneurs In the Pipeline by Del Loc

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Delivery Location ID]
- Count(Entrepreneurs.[Entrepreneur ID])

## Where Clause

```
(((Entrepreneurs.[Distribution Model ID])=Forms![Frm Reports Date Distribution M
```

## SQL

```sql
SELECT Entrepreneurs.[Delivery Location ID], Count(Entrepreneurs.[Entrepreneur ID]) FROM [Entrepreneurs], [ProcessStatus] WHERE (((Entrepreneurs.[Distribution Model ID])=Forms![Frm Reports Date Distribution M
```
