# Query: Qry Get Line Manager

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- People

## Columns Selected

- People.[People ID]
- [First Name] & \
- Email

## SQL

```sql
SELECT People.[People ID], [First Name] & \, People.Email FROM [People]
```
