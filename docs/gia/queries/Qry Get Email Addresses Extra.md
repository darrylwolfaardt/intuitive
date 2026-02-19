# Query: Qry Get Email Addresses Extra

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Purple
- DatabaseUsers
- Purple Panel Extra Notification Usernames

## Columns Selected

- DatabaseUsers.[Email Address]

## Where Clause

```
(((DatabaseUsers.[Email Address]) Is Not Null))
```

## SQL

```sql
SELECT DatabaseUsers.[Email Address] FROM [Purple Panel Extra Notification Usernames], [DatabaseUsers] WHERE (((DatabaseUsers.[Email Address]) Is Not Null))
```
