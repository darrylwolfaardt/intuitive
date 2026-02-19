# Query: JB Emails to Move

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- People

## Columns Selected

- Email
- People.[First Name]
- People.[Last Name]

## Where Clause

```
(((People.Email) Like \"*raizcorp*\"))
```

## SQL

```sql
SELECT People.Email, People.[First Name], People.[Last Name] FROM [People] WHERE (((People.Email) Like \"*raizcorp*\"))
```
