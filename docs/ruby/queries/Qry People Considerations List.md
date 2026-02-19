# Query: Qry People Considerations List

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Application Considerations
- People
- Applications

## Columns Selected

- People.[People ID]
- [Last Name] & \
- [Application Considerations].[Job ID]

## SQL

```sql
SELECT People.[People ID], [Last Name] & \, [Application Considerations].[Job ID] FROM [People], [Applications], [Application Considerations]
```
