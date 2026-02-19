# Query: Qry Sum Total Extra Sponsor Elements by Sales Brief

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales
- Sales Brief Extra Sponsor Elements

## Columns Selected

- [Sales Brief Extra Sponsor Elements].[Sales Brief ID]
- Sum([Sales Brief Extra Sponsor Elements].[Sponsorship Amount])

## SQL

```sql
SELECT [Sales Brief Extra Sponsor Elements].[Sales Brief ID], Sum([Sales Brief Extra Sponsor Elements].[Sponsorship Amount]) FROM [Sales Brief Extra Sponsor Elements]
```
