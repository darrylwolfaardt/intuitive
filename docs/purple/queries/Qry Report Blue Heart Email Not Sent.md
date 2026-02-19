# Query: Qry Report Blue Heart Email Not Sent

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- DatabaseUsers
- ProcessStatus
- Entrepreneurs

## Columns Selected

- Entrepreneurs.[Process Status ID]
- Status
- ProcessStatus.[Step Number]
- Entrepreneurs.[Date Status Changed]
- Entrepreneurs.[Date Blue Heart Email Sent]
- Entrepreneurs.[Email Address]
- Entrepreneurs.[First Name]
- Surname
- [DatabaseUsers].[First Name] & \
- OwnedBy

## Where Clause

```
(((ProcessStatus.[Step Number])=3) AND ((Entrepreneurs.[Date Blue Heart Email Se
```

## SQL

```sql
SELECT Entrepreneurs.[Process Status ID], ProcessStatus.Status, ProcessStatus.[Step Number], Entrepreneurs.[Date Status Changed], Entrepreneurs.[Date Blue Heart Email Sent], Entrepreneurs.[Email Address], Entrepreneurs.[First Name], Entrepreneurs.Surname, [DatabaseUsers].[First Name] & \, Entrepreneurs.OwnedBy FROM [Entrepreneurs], [ProcessStatus], [DatabaseUsers] WHERE (((ProcessStatus.[Step Number])=3) AND ((Entrepreneurs.[Date Blue Heart Email Se
```
