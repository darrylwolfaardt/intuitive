# Query: Qry User List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- DatabaseUsers

## Columns Selected

- DatabaseUsers.[User ID]
- Username
- Department

## SQL

```sql
SELECT DatabaseUsers.[User ID], DatabaseUsers.Username, DatabaseUsers.Department FROM [DatabaseUsers]
```
