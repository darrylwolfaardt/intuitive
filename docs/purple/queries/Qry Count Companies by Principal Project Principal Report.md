# Query: Qry Count Companies by Principal Project Principal Report

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- vwPurpleCountCompaniesbyPrincipalProjectPrincipalReport

## Columns Selected

- vwPurpleCountCompaniesbyPrincipalProjectPrincipalReport.[Principal Project ID]
- Count(vwPurpleCountCompaniesbyPrincipalProjectPrincipalReport.[Entrepreneur Comp

## SQL

```sql
SELECT vwPurpleCountCompaniesbyPrincipalProjectPrincipalReport.[Principal Project ID], Count(vwPurpleCountCompaniesbyPrincipalProjectPrincipalReport.[Entrepreneur Comp FROM [vwPurpleCountCompaniesbyPrincipalProjectPrincipalReport]
```
