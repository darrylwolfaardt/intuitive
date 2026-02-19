# Query: JB Qry Append Graduation Ceremony Locations

**Type:** Delete  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Product Graduation Ceremony
- Product

## Columns Selected

- [Product Graduation Ceremony].[Product Graduation Ceremony ID]
- [Product Graduation Ceremony].[Where Ceremony Held]

## Where Clause

```
((([Product Graduation Ceremony].[Where Ceremony Held]) Is Not Null))
```

## SQL

```sql
SELECT [Product Graduation Ceremony].[Product Graduation Ceremony ID], [Product Graduation Ceremony].[Where Ceremony Held] FROM [Product Graduation Ceremony] WHERE ((([Product Graduation Ceremony].[Where Ceremony Held]) Is Not Null))
```
