# Query: Qry Report Workshop Attendance Register

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur Company
- Entrepreneurs
- ProcessStatus

## Columns Selected

- Entrepreneurs.[Process Status ID]
- Entrepreneurs.[Recommended Principal Project ID]
- Entrepreneurs.[Delivery Location ID]
- [First Name] & \
- Status

## Where Clause

```
(((Entrepreneurs.[Process Status ID])=76 Or (Entrepreneurs.[Process Status ID])=
```

## Order By

[First Name] & \

## SQL

```sql
SELECT Entrepreneurs.[Process Status ID], Entrepreneurs.[Recommended Principal Project ID], Entrepreneurs.[Delivery Location ID], [First Name] & \, ProcessStatus.Status FROM [Entrepreneurs], [Entrepreneur Company], [ProcessStatus] WHERE (((Entrepreneurs.[Process Status ID])=76 Or (Entrepreneurs.[Process Status ID])=
```
