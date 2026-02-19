# Query: Qry Principal Project List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Qry Sum Total Billed by Principal Project
- Principals
- Principal Projects
- Qry Sum Total Spend by Principal Project

## Columns Selected

- [Principal Projects].[Principal Project ID]
- Principal
- [Principal] & \
- [Principal Projects].[Contract Start Date]

## SQL

```sql
SELECT [Principal Projects].[Principal Project ID], Principals.Principal, [Principal] & \, [Principal Projects].[Contract Start Date] FROM [Principals], [Principal Projects], [Qry Sum Total Spend by Principal Project], [Qry Sum Total Billed by Principal Project]
```
