# Query: Qry SubRpt Termination Marketing by Principal Project

**Type:** Select  
**Has Parameters:** Yes  
**Has Joins:** No  
**Has Subquery:** No

## Tables Referenced

- vwPurpleSubRptTerminatedMarketingbyPrincipalProject

## Columns Selected

- Count(vwPurpleSubRptTerminatedMarketingbyPrincipalProject.[Entrepreneur ID])

## Where Clause

```
(((IIf(IsNull([Principal Project ID]),[Recommended Principal Project ID],[Princi
```

## SQL

```sql
SELECT Count(vwPurpleSubRptTerminatedMarketingbyPrincipalProject.[Entrepreneur ID]) FROM [vwPurpleSubRptTerminatedMarketingbyPrincipalProject] WHERE (((IIf(IsNull([Principal Project ID]),[Recommended Principal Project ID],[Princi
```
