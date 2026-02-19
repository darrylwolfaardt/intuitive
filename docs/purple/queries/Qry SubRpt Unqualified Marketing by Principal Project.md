# Query: Qry SubRpt Unqualified Marketing by Principal Project

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- vwPurpleSubRptUnqualifiedMarketingbyPrincipalProject

## Columns Selected

- Count(vwPurpleSubRptUnqualifiedMarketingbyPrincipalProject.[Entrepreneur ID])

## Where Clause

```
(((IIf(IsNull([Principal Project ID]),[Recommended Principal Project ID],[Princi
```

## SQL

```sql
SELECT Count(vwPurpleSubRptUnqualifiedMarketingbyPrincipalProject.[Entrepreneur ID]) FROM [vwPurpleSubRptUnqualifiedMarketingbyPrincipalProject] WHERE (((IIf(IsNull([Principal Project ID]),[Recommended Principal Project ID],[Princi
```
