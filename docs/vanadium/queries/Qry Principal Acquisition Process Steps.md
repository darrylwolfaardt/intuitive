# Query: Qry Principal Acquisition Process Steps

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Principal Acquisition Process Steps
- Product
- Product Principal Acquisition Process

## Columns Selected

- [Product Principal Acquisition Process].[Product Principal Acquisition Process I
- [Product Principal Acquisition Process].[Product ID]
- [Principal Acquisition Process Steps].[Principal Acquisition Process Step]
- [Product Principal Acquisition Process].[Step Number]
- [Principal Acquisition Process Steps].[Sort Order]

## SQL

```sql
SELECT [Product Principal Acquisition Process].[Product Principal Acquisition Process I, [Product Principal Acquisition Process].[Product ID], [Principal Acquisition Process Steps].[Principal Acquisition Process Step], [Product Principal Acquisition Process].[Step Number], [Principal Acquisition Process Steps].[Sort Order] FROM [Product Principal Acquisition Process], [Principal Acquisition Process Steps]
```
