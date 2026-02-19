# Query: Qry Sum Total Distribution Model Fees by Sales Brief

**Type:** Select  
**Has Parameters:** No  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- Sales
- Sales Brief Finance Distribution Model Type Fees

## Columns Selected

- [Sales Brief Finance Distribution Model Type Fees].[Sales Brief ID]
- Sum(IIf(IsNull([Set-up Fee]),0,[Set-up Fee])+IIf(IsNull([Management Fee]),0,[Man

## SQL

```sql
SELECT [Sales Brief Finance Distribution Model Type Fees].[Sales Brief ID], Sum(IIf(IsNull([Set-up Fee]),0,[Set-up Fee])+IIf(IsNull([Management Fee]),0,[Man FROM [Sales Brief Finance Distribution Model Type Fees]
```
