# Query: Qry SubRpt Principal Project Pillars

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Project Pillars
- Principal

## Columns Selected

- [Principal Project Pillars].[Principal Project Pillar ID]
- [Principal Project Pillars].[Principal Project ID]
- [Principal Project Pillars].[BBBEE Pillar]
- [Principal Project Pillars].[Amount Sponsored]
- [Principal Project Pillars].[Number of Companies Required]
- IIf([Does Principal Approve Entrepreneurs]=True,\
- [Principal Project Pillars].[Entrepreneur Delivery Date]

## SQL

```sql
SELECT [Principal Project Pillars].[Principal Project Pillar ID], [Principal Project Pillars].[Principal Project ID], [Principal Project Pillars].[BBBEE Pillar], [Principal Project Pillars].[Amount Sponsored], [Principal Project Pillars].[Number of Companies Required], IIf([Does Principal Approve Entrepreneurs]=True,\, [Principal Project Pillars].[Entrepreneur Delivery Date] FROM [Principal Project Pillars]
```
