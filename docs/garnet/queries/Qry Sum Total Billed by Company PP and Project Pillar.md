# Query: Qry Sum Total Billed by Company PP and Project Pillar

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Entrepreneur
- Entrepreneur Company Programme Years
- Entrepreneur Company Monthly Billings
- Entrepreneur Company Principal Projects

## Columns Selected

- [Entrepreneur Company Programme Years].[Entrepreneur Company ID]
- [Entrepreneur Company Monthly Billings].[Entrepreneur Company Principal Project 
- [Entrepreneur Company Monthly Billings].[Principal Project Pillar ID]
- Sum([Entrepreneur Company Monthly Billings].[Billing Amount])

## SQL

```sql
SELECT [Entrepreneur Company Programme Years].[Entrepreneur Company ID], [Entrepreneur Company Monthly Billings].[Entrepreneur Company Principal Project , [Entrepreneur Company Monthly Billings].[Principal Project Pillar ID], Sum([Entrepreneur Company Monthly Billings].[Billing Amount]) FROM [Entrepreneur Company Monthly Billings], [Entrepreneur Company Principal Projects], [Entrepreneur Company Programme Years]
```
