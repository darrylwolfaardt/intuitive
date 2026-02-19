# Query: SubQry Company Needs Replacement List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company Programme Years
- Principal Project Pillars
- Principal Projects
- Entrepreneur Company
- Entrepreneur
- Principals
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec
- [Entrepreneur Company Principal Projects].[Principal Project Pillar ID]
- [Entrepreneur Company].[Entrepreneur Company ID]
- [Entrepreneur Company Principal Projects].[Replacement Status]
- [Entrepreneur Company].[Company Name]
- [Principal] & \
- [Principal Project Pillars].[BBBEE Pillar]
- [Entrepreneur Company Principal Projects].[Allocated Amount]

## Where Clause

```
((([Entrepreneur Company Principal Projects].[Replacement Status])=\"Needs Repla
```

## SQL

```sql
SELECT [Entrepreneur Company Principal Projects].[Entrepreneur Company Principal Projec, [Entrepreneur Company Principal Projects].[Principal Project Pillar ID], [Entrepreneur Company].[Entrepreneur Company ID], [Entrepreneur Company Principal Projects].[Replacement Status], [Entrepreneur Company].[Company Name], [Principal] & \, [Principal Project Pillars].[BBBEE Pillar], [Entrepreneur Company Principal Projects].[Allocated Amount] FROM [Entrepreneur Company], [Entrepreneur Company Programme Years], [Entrepreneur Company Principal Projects], [Principal Project Pillars], [Principal Projects], [Principals] WHERE ((([Entrepreneur Company Principal Projects].[Replacement Status])=\"Needs Repla
```
