# Query: Qry Report Contract End Date Expire

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- CompanyStatus
- Entrepreneur Company
- Qry Get Last Programme Year ID by Company
- ProcessStatus
- Entrepreneur Company Programme Years
- Entrepreneurs
- Delivery Locations

## Columns Selected

- Entrepreneurs.[Entrepreneur ID]
- Entrepreneurs.[Process Status ID]
- [Entrepreneur Company].[Company Status ID]
- Entrepreneurs.[Date Record Created]
- Entrepreneurs.[Delivery Location ID]
- [Delivery Locations].[Delivery Location]
- [First Name] & \
- [Entrepreneur Company].[Company Name]

## Where Clause

```
(((Entrepreneurs.[Process Status ID])=91) AND (([Entrepreneur Company].[Company 
```

## SQL

```sql
SELECT Entrepreneurs.[Entrepreneur ID], Entrepreneurs.[Process Status ID], [Entrepreneur Company].[Company Status ID], Entrepreneurs.[Date Record Created], Entrepreneurs.[Delivery Location ID], [Delivery Locations].[Delivery Location], [First Name] & \, [Entrepreneur Company].[Company Name] FROM [Entrepreneurs], [ProcessStatus], [Entrepreneur Company], [Delivery Locations], [CompanyStatus], [Qry Get Last Programme Year ID by Company], [Entrepreneur Company Programme Years] WHERE (((Entrepreneurs.[Process Status ID])=91) AND (([Entrepreneur Company].[Company 
```
