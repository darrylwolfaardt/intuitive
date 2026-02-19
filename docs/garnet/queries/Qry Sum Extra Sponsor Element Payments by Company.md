# Query: Qry Sum Extra Sponsor Element Payments by Company

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company Extra Sponsor Payments

## Columns Selected

- [Entrepreneur Company Extra Sponsor Payments].[Entrepreneur Company Extra Sponso
- Sum([Entrepreneur Company Extra Sponsor Payments].[Payment Amount])

## SQL

```sql
SELECT [Entrepreneur Company Extra Sponsor Payments].[Entrepreneur Company Extra Sponso, Sum([Entrepreneur Company Extra Sponsor Payments].[Payment Amount]) FROM [Entrepreneur Company Extra Sponsor Payments]
```
